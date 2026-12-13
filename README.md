# 会员空间平台 · 会员列表批量操作与导入预览原型（WB-MEM-LIST）

本仓库为工单 **#3089（`【S1-PROTO-004】`）** 的交付物：面向 `WB-MEM-LIST` 会员列表页的静态可点击 HTML 原型、交互说明文档、状态画板截图及自动化验收测试。

## 交付内容

- `index.html`：静态可点击原型（纯前端单文件，无需构建工具，无任何外部第三方 SDK），覆盖：
  - **批量选择与顶部操作条**：勾选行后展示「已选 N 家」、批量打标签、批量分配负责员工、申请导出、取消选择。
  - **批量操作弹窗**：打标签弹窗（搜索已有标签 + 新建标签）、分配负责人弹窗（列出员工及当前负责会员数）、申请导出弹窗（填写用途，提交后进入「待主管审批」，原型中不存在任何直接下载入口）。
  - **导入五步流程**：下载 Excel 模板 → 上传文件 → 解析预览表（包含「新增」「疑似重复」「字段错误」各 2 行虚构样例，疑似重复行标注匹配企业与匹配依据）→ 确认导入 → 结果页（成功/跳过/失败数及失败明细下载）。
  - **状态画板**：上传中进度条、文件格式错误、超过 500 行限制提示、导入接口报错 3 种异常独立画板。
  - **URL 参数直达**：支持 `?selected=3`、`?modal=tag|owner|export|export_pending`、`?view=import_step1|import_upload|import_uploading|import_preview|import_confirm|import_result|err_format|err_500|err_api`。
- `docs/interaction_spec.md`：完整交互规范与后续前后端接口对接点（Mock 桩说明）。
- `screenshots/`：6 张独立状态截图（MD5 均互不相同）：
  - `batch_bar_3_selected.png`
  - `export_pending_approval.png`
  - `import_preview_states.png`
  - `error_format.png`
  - `error_over_500.png`
  - `error_api.png`
- `tests/test_wb_mem_list.py`：验收标准自动化校验测试。

## 运行与测试方法

1. 本地预览原型：在仓库根目录执行 `python -m http.server 8080`，随后在浏览器中打开 `index.html`。
2. 运行自动化测试：

```bash
python -m pytest -v
```

### 测试结果

```text
5 passed in 0.13s
```
