import hashlib
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_PATH = ROOT / "index.html"
SPEC_PATH = ROOT / "docs" / "interaction_spec.md"
SHOTS_DIR = ROOT / "screenshots"


def read_html() -> str:
    return HTML_PATH.read_text(encoding="utf-8")


def test_required_files_exist():
    assert HTML_PATH.is_file(), "index.html missing"
    assert SPEC_PATH.is_file(), "docs/interaction_spec.md missing"
    assert (ROOT / "README.md").is_file(), "README.md missing"


def test_batch_toolbar_and_modals():
    html = read_html()
    assert "WB-MEM-LIST" in html
    for label in ["已选", "批量打标签", "批量分配负责员工", "申请导出", "取消选择"]:
        assert label in html, f"Missing batch toolbar label: {label}"
    # Tag modal: search existing tags + create new tag
    assert "搜索已有标签" in html
    assert "新建标签" in html
    # Owner modal: staff list with current member count
    assert "当前负责" in html
    # URL query param support
    assert "URLSearchParams" in html
    assert 'params.get("selected")' in html
    assert 'params.get("modal")' in html
    assert 'params.get("view")' in html


def test_import_five_steps_and_preview_rows():
    html = read_html()
    for step in ["下载 Excel 模板", "上传文件", "解析预览表", "确认导入", "结果页"]:
        assert step in html, f"Missing import step: {step}"

    # Verify at least 2 rows each for 新增, 疑似重复, 字段错误 in importPreviewRows
    new_count = len(re.findall(r'status:\s*"新增"', html))
    dup_count = len(re.findall(r'status:\s*"疑似重复"', html))
    err_count = len(re.findall(r'status:\s*"字段错误"', html))
    assert new_count >= 2, f"Expected >=2 新增 rows, got {new_count}"
    assert dup_count >= 2, f"Expected >=2 疑似重复 rows, got {dup_count}"
    assert err_count >= 2, f"Expected >=2 字段错误 rows, got {err_count}"

    # Verify match reasons for duplicate rows
    assert "统一社会信用代码一致" in html
    assert "企业名称相似" in html
    # Result page metrics
    assert "失败明细" in html


def test_export_approval_no_direct_download():
    html = read_html()
    assert "导出用途说明" in html
    assert "待主管审批" in html
    assert "不提供直接下载入口" in html
    assert "不存在任何直接下载入口" in html
    # Ensure no direct member export download button exists
    assert "直接下载会员" not in html
    assert "立即下载导出" not in html


def test_state_artboards_and_distinct_screenshots():
    html = read_html()
    # Uploading progress + 3 error artboards
    assert "uploadProgressBar" in html
    assert "文件格式错误" in html
    assert "超过 500 行限制提示" in html
    assert "导入接口报错" in html

    expected_shots = [
        "batch_bar_3_selected.png",
        "export_pending_approval.png",
        "import_preview_states.png",
        "error_format.png",
        "error_over_500.png",
        "error_api.png",
    ]
    hashes = set()
    for name in expected_shots:
        p = SHOTS_DIR / name
        assert p.is_file(), f"Missing screenshot: {name}"
        data = p.read_bytes()
        assert len(data) > 5000, f"Screenshot too small: {name}"
        hashes.add(hashlib.md5(data).hexdigest())
    assert len(hashes) == len(expected_shots), "Duplicate screenshot MD5 detected"
