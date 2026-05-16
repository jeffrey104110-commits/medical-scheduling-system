# 🏥 智慧醫療人員排班與 SOP 管理系統 (Medical Scheduling System)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.0%2B-green?logo=django)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/Django%20REST%20Framework-3.14%2B-red)](https://www.django-rest-framework.org/)
[![JWT](https://img.shields.io/badge/JWT-Authentication-orange?logo=json-web-tokens)](https://jwt.io/)

本專案是一套專為醫療機構設計的企業級後端 API 系統，基於 **Django REST Framework (DRF)** 打造。系統核心聚焦於醫護人員的**智慧排班衝突偵測演算法**、**嚴格的基於角色存取控制 (RBAC)**，以及**醫療標準作業程序 (SOP) 的安全管理**。

---

## 🚀 專案核心亮點 (Core Highlights)

### 1. 🛡️ 智慧排班衝突偵測演算法 (Overlap Detection)
在資料寫入資料庫前的最後關卡，透過全域驗證（Serializer Validation）進行強力防禦。採用高效的時間重疊精簡公式，精準攔截任何時間衝突的排班：
* **防禦防線 1：** 嚴格限制 `end_time` 必須晚於 `start_time`。
* **防禦防線 2 (核心演算法)：** 透過 `start_time__lt=end_time` 與 `end_time__gt=start_time` 進行 ORM 級別的交叉比對，並在更新 (Update) 時自動排除自身，完美兼顧效能與精準度。

### 2. 🔐 角色權限分流控制 (RBAC)
結合 **Simple JWT** 認證機制，在 API 視圖層（View）實作無情的權限防線：
* **行政主管 (ADMIN)：** 具備最高權限，可查閱全院排班表、建立/修改排班，並擁有 SOP 的管理權限。
* **一般醫護人員 (DOCTOR/NURSE)：** 僅能查閱與自身相關的排班表，且對 SOP 僅有唯讀權限。

### 3. 📂 業界標準專案架構
專案採用清晰的模組化結構（`apps/` 分層），將認證、SOP、排班獨立解耦，並實作環境變數切分，具備高度的可擴充性與維護性。

---

## 📂 專案目錄結構

```text
medical-scheduling-system/
├── apps/
│   ├── medical_auth/       # 使用者認證模組 (擴充自定義 User Model、JWT 簽發)
│   ├── medical_sop/        # 醫療標準作業程序模組 (SOP 唯讀/管理權限)
│   └── medical_schedule/   # 智慧排班模組 (衝突偵測演算法、主管權限防線)
├── config/                 # 專案核心配置 (URL 總路由、WSGI)
│   └── settings/           # 環境配置
├── requirements/           # 環境依賴切分 (base.txt, local.txt)
├── templates/              # 前端網頁模板預留空間
└── manage.py