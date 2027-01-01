"""Taiwan localization smoke tests with a real Chromium and offline scripted responses."""
import json
from pathlib import Path
import runpy

from fakes import FakeResponses, call, say
from test_web_user_input import Finish
import test_web_e2e as e2e
import test_web_model_picker_groups as groups


def test_every_upstream_ui_translation_has_taiwan_value():
    root = Path(__file__).resolve().parents[1]
    locale = runpy.run_path(str(root / "scripts/web_locales.py"))
    assert not list(locale["check"]())
    pack = locale["catalog"](root / "src/freehand/web/locale-zh-TW.js")
    assert pack["Persistent"] == "持續推理"
    assert pack["Settings"] == "設定"
    assert pack["New conversation"] == "新增對話"
    assert pack["Archived"] == "已封存"
    assert pack["Notify only"] == "僅通知"
    assert pack["Install and restart"] == "安裝並重新啟動"
    assert pack["Up next"] == "下一則"
    assert pack["$1 more"] == "還有 $1 則"
    assert pack["This conversation now uses $1 on $2"] == "此對話目前使用 $2 的 $1"


def test_fresh_profile_language_switch_and_content_preserved(tmp_path, isolated_home, chrome_binary):
    page = e2e.CDPPage(chrome_binary, default_language=None)
    srv = FakeResponses([[say("Settings")]])
    httpd = e2e._serve_page(tmp_path, srv, page)
    selector = "Array.from(document.querySelectorAll('select')).find(s=>[...s.options].some(o=>o.value==='zh-TW'))"
    try:
        page.wait_for("document.documentElement.lang === 'zh-TW' && $('settings').innerText.includes('設定')")
        assert page.eval("$('input').placeholder") == "輸入問題，或描述你想完成的工作"
        page.eval("openSettings('appearance'); true")
        page.wait_for(f"Boolean({selector})")
        assert page.eval(f"({selector}).value") == "zh-TW"
        for value, lang, expected in [("en", "en", "Settings"), ("zh", "zh-CN", "设置"),
                                      ("zh-TW", "zh-TW", "設定")]:
            page.eval(f"(() => {{const s={selector};s.value={json.dumps(value)};"
                      "s.dispatchEvent(new Event('change'));})()")
            page.wait_for(f"document.documentElement.lang === {json.dumps(lang)} && "
                          f"$('settings').innerText.includes({json.dumps(expected)}) && ({selector}).value === "
                          f"{json.dumps(value)}")
        page.call("Page.reload")
        page.wait_for("typeof view !== 'undefined' && !!view.overview && document.documentElement.lang==='zh-TW'")
        e2e._type(page, "Settings")
        e2e._press(page, "Enter", 13)
        page.wait_for("view.state && !view.state.busy && document.querySelector('#log .say')?.textContent.includes('Settings')")
        assert "Settings" in page.eval("document.querySelector('#log .say').textContent")
        assert "Settings" in page.eval("document.querySelector('#log .you').textContent")
        assert not page.exceptions
    finally:
        httpd.shutdown()
        httpd.server_close()
        srv.close()
        page.close()


def test_new_question_chrome_translated_but_model_question_and_answers_unchanged(
        tmp_path, isolated_home, chrome_binary):
    questions = [{"title": "Settings", "options": ["Search", "Cancel"]}, {"title": "File name?"}]
    finish = Finish()
    srv = FakeResponses([[call("request_user_input", 1, questions=questions)], finish, [say("Saved.")]])
    page = e2e.CDPPage(chrome_binary, default_language=None)
    httpd = e2e._serve_page(tmp_path, srv, page)
    try:
        page.wait_for("document.documentElement.lang === 'zh-TW'")
        e2e._type(page, "Add export")
        e2e._press(page, "Enter", 13)
        page.wait_for("!$('questions').hidden && document.querySelector('.question-title').textContent === 'Settings'")
        page.wait_for("document.querySelector('.question-actions .btn')?.innerText === '下一題'")
        assert page.eval("document.querySelector('.answer-text').textContent") == "Search"
        page.eval("document.querySelector('.question-toggle').click()")
        page.wait_for("document.querySelector('.question-toggle').title === 'Settings'")
        page.eval("document.querySelector('.question-toggle').click()")
        assert page.eval("document.querySelector('.custom-answer').placeholder") == "其他回答…"
        page.eval("document.querySelector('.answer-choice').click()")
        page.eval("document.querySelector('.question-actions .btn').click()")
        page.wait_for("document.querySelector('.question-actions .btn')?.innerText === '傳送回答'")
        finish.after_edit(page)
        page.eval("document.querySelectorAll('.custom-answer')[1].focus()")
        page.call("Input.insertText", {"text": "report.csv"})
        page.eval("document.querySelector('.question-actions .btn').click()")
        page.wait_for("$('questions').hidden && document.body.innerText.includes('Saved.')")
        assert "Search" in str(srv.requests[2]["input"])
        assert "report.csv" in str(srv.requests[2]["input"])
        assert not page.exceptions
    finally:
        finish.release.set()
        httpd.shutdown()
        httpd.server_close()
        srv.close()
        page.close()


# Reuse upstream offline connection fixtures. No calls to model providers are made.

client = groups.client
chrome_page = e2e.chrome_page


def test_zh_tw_running_conversation_switches_connections(client, chrome_page, monkeypatch):
    a, b, _ = groups.services(client, monkeypatch)
    sid = groups.wb.create(client)
    page = chrome_page
    groups.start(page, client, sid)
    page.eval("freehandLanguage('zh-TW')")
    groups.open_picker(page)
    page.eval(f"{groups.SWITCH}.click()")
    page.wait_for("document.querySelector('.picker-manage').textContent==='管理連線'")
    assert page.eval("document.querySelector('.picker-item .picker-note').textContent") == "目前"
    assert page.eval("document.querySelector('.pop.models input').placeholder") == "搜尋模型、連線或來源"
    page.eval(f"{groups.SWITCH}.click()")
    groups.browse(page, b)
    page.wait_for(f"Boolean({groups.option(b, groups.DEEPSEEK[1])})")
    page.eval(f"{groups.option(b, groups.DEEPSEEK[1])}.click()")
    page.wait_for(f"pickerConnection() === {b!r} && modelNow() === {groups.DEEPSEEK[1]!r}")
    page.wait_for("[...document.querySelectorAll('.toast')].some(t=>"
                  f"t.textContent.includes('此對話目前使用 B 的 {groups.DEEPSEEK[1]}'))")
    assert groups.wb.get(client, "connections")[1]["active"] == a
    groups.clean(page)
