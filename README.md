# Campus Secondhand Trading System

## 1. 项目简介

本项目是一个基于前后端分离架构开发的校园二手交易系统，主要面向校园内部闲置物品交易场景。系统围绕学生日常二手交易需求，提供用户注册登录、商品发布、商品浏览、商品搜索、商品收藏、留言咨询、订单交易以及后台审核管理等功能。

在传统校园二手交易方式中，用户通常依赖微信群、QQ群或朋友圈发布闲置信息，存在商品信息分散、检索不方便、商品状态不明确、交易记录缺失、管理不规范等问题。本系统通过搭建统一的校园二手交易平台，对商品信息、用户信息和交易流程进行集中管理，提高校园二手交易的信息化程度和管理效率。

项目后端采用 FastAPI + SQLAlchemy + MySQL 实现，前端采用 Vue3 + Vite + Pinia + Axios + Element Plus 实现，整体采用前后端分离开发模式。

## 2. 技术栈

### 2.1 后端技术

* Python
* FastAPI
* SQLAlchemy
* MySQL
* PyMySQL
* Pydantic
* JWT
* Passlib / bcrypt
* Uvicorn

### 2.2 前端技术

* Vue3
* Vite
* JavaScript
* Vue Router
* Pinia
* Axios
* Element Plus

### 2.3 开发工具

* VS Code
* PowerShell
* MySQL 8.0
* Git
* Swagger UI

## 3. 系统功能

### 3.1 用户端功能

用户端主要面向普通用户，已实现以下功能：

* 用户注册
* 用户登录
* JWT 登录鉴权
* 首页商品浏览
* 商品关键词搜索
* 商品分类筛选
* 商品价格排序
* 商品详情查看
* 商品图片展示
* 发布商品
* 上传商品图片
* 查看我的商品
* 下架我的商品
* 收藏商品
* 取消收藏
* 查看我的收藏
* 商品留言
* 删除自己的留言
* 创建订单
* 查看我买到的订单
* 查看我卖出的订单
* 取消订单
* 确认完成订单
* 查看个人资料
* 修改手机号、邮箱、头像地址
* 修改密码
* 退出登录

### 3.2 管理员端功能

管理员端主要面向系统管理员，已实现以下功能：

* 管理员登录
* 后台首页统计
* 查看用户数量、商品数量、订单数量等系统数据
* 查看全部商品
* 按商品状态筛选商品
* 审核通过商品
* 驳回商品并填写原因
* 查看所有用户
* 禁用用户
* 启用用户
* 查看分类列表
* 新增商品分类
* 编辑商品分类
* 删除商品分类

## 4. 项目目录结构

```text
campus-secondhand/
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── requirements.txt
│   ├── .env
│   ├── .env.example
│   ├── models/
│   │   ├── user.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── order.py
│   │   ├── favorite.py
│   │   └── message.py
│   ├── schemas/
│   │   ├── user.py
│   │   ├── user_center.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── order.py
│   │   ├── favorite.py
│   │   ├── message.py
│   │   └── admin.py
│   ├── routers/
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── order.py
│   │   ├── favorite.py
│   │   ├── message.py
│   │   ├── upload.py
│   │   └── admin.py
│   ├── utils/
│   │   ├── password.py
│   │   └── jwt.py
│   └── uploads/
│       └── products/
│
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── api/
│       │   ├── request.js
│       │   ├── auth.js
│       │   ├── user.js
│       │   ├── category.js
│       │   ├── product.js
│       │   ├── order.js
│       │   ├── favorite.js
│       │   ├── message.js
│       │   ├── upload.js
│       │   └── admin.js
│       ├── router/
│       │   └── index.js
│       ├── store/
│       │   └── user.js
│       ├── views/
│       │   ├── Home.vue
│       │   ├── Login.vue
│       │   ├── Register.vue
│       │   ├── ProductDetail.vue
│       │   ├── ProductPublish.vue
│       │   ├── MyProducts.vue
│       │   ├── MyOrders.vue
│       │   ├── MyFavorites.vue
│       │   ├── Profile.vue
│       │   └── admin/
│       │       ├── Dashboard.vue
│       │       ├── ProductAudit.vue
│       │       ├── UserManage.vue
│       │       └── CategoryManage.vue
│       ├── App.vue
│       └── main.js
│
├── README.md
└── .gitignore
```

## 5. 数据库配置

### 5.1 创建数据库

进入 MySQL 后执行：

```sql
CREATE DATABASE IF NOT EXISTS campus_secondhand
DEFAULT CHARACTER SET utf8mb4
DEFAULT COLLATE utf8mb4_unicode_ci;
```

查看数据库是否创建成功：

```sql
SHOW DATABASES;
```

### 5.2 后端环境变量

后端配置文件位于：

```text
backend/.env
```

示例配置如下：

```env
APP_NAME=Campus Secondhand Trading System
APP_VERSION=1.0.0
DEBUG=True

DATABASE_HOST=127.0.0.1
DATABASE_PORT=3306
DATABASE_USER=root
DATABASE_PASSWORD=你的数据库密码
DATABASE_NAME=campus_secondhand

JWT_SECRET_KEY=campus_secondhand_secret_key
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=1440

UPLOAD_DIR=uploads
```

说明：`.env` 文件中包含数据库密码等本地敏感信息，不建议提交到远程仓库。

## 6. 后端启动方式

进入后端目录：

```powershell
cd E:\campus-secondhand\backend
```

安装依赖：

```powershell
pip install -r requirements.txt
```

启动后端服务：

```powershell
uvicorn main:app --reload
```

后端启动成功后，访问接口文档：

```text
http://127.0.0.1:8000/docs
```

如果 Swagger UI 能正常打开，说明后端服务启动成功。

## 7. 前端启动方式

进入前端目录：

```powershell
cd E:\campus-secondhand\frontend
```

安装依赖：

```powershell
npm install
```

启动前端服务：

```powershell
npm run dev
```

前端启动成功后，访问：

```text
http://localhost:5173/
```

## 8. 测试账号

当前开发测试过程中使用过以下账号：

### 8.1 管理员账号

```text
用户名：test002
角色：管理员
```

### 8.2 普通用户账号

```text
用户名：test003
角色：普通用户
```

```text
用户名：test004
角色：普通用户
```

说明：部分账号在测试过程中修改过密码，实际使用时以本地数据库中当前密码为准。

## 9. 主要业务流程

### 9.1 商品发布与审核流程

1. 普通用户登录系统。
2. 进入发布商品页面。
3. 填写商品标题、价格、分类和描述。
4. 上传商品图片。
5. 提交商品发布请求。
6. 商品进入 pending 待审核状态。
7. 管理员进入商品审核页面。
8. 管理员审核通过后，商品状态变为 on_sale。
9. 商品出现在首页公开商品列表中。

### 9.2 商品交易流程

1. 买家登录系统。
2. 在首页浏览商品。
3. 进入商品详情页。
4. 可以收藏商品或发布留言咨询。
5. 点击立即下单。
6. 系统创建订单。
7. 买家可在“我的订单”中查看购买订单。
8. 卖家可在“我的订单”中查看出售订单。
9. 买家确认完成订单后，订单状态变为 completed。

### 9.3 管理员管理流程

1. 管理员登录系统。
2. 进入后台首页查看系统统计数据。
3. 在商品审核页面查看待审核商品。
4. 对商品执行审核通过或驳回操作。
5. 在用户管理页面查看用户列表。
6. 对普通用户执行禁用或启用操作。
7. 在分类管理页面维护商品分类。

## 10. 已实现接口模块

### 10.1 后端接口模块

* `/api/auth`：用户认证模块
* `/api/users`：用户中心模块
* `/api/categories`：商品分类模块
* `/api/products`：商品管理模块
* `/api/orders`：订单管理模块
* `/api/favorites`：收藏管理模块
* `/api/messages`：留言管理模块
* `/api/upload`：图片上传模块
* `/api/admin`：管理员统计模块

### 10.2 前端页面模块

* `/`：首页商品列表
* `/login`：用户登录
* `/register`：用户注册
* `/products/:id`：商品详情
* `/publish`：发布商品
* `/my/products`：我的商品
* `/my/orders`：我的订单
* `/my/favorites`：我的收藏
* `/profile`：个人中心
* `/admin`：管理员后台首页
* `/admin/products`：商品审核管理
* `/admin/users`：用户管理
* `/admin/categories`：分类管理

## 11. 当前开发进度

目前系统主要功能已经基本完成。

后端方面，已经实现用户、商品、分类、订单、收藏、留言、上传和管理员统计等核心接口。前端方面，已经完成用户端主要页面和管理员端主要页面，并完成了大部分前后端联调。

当前系统已经可以完成以下完整流程：

```text
用户注册登录
→ 发布商品并上传图片
→ 管理员审核商品
→ 首页展示在售商品
→ 用户查看商品详情
→ 收藏商品 / 发布留言
→ 创建订单
→ 查看买入和卖出订单
→ 管理员查看系统统计并管理商品、用户和分类
```

## 12. 后续优化方向

后续可以继续从以下几个方面进行优化：

1. 优化前端整体界面风格，使页面更加统一。
2. 增加分页功能，避免商品或用户数量过多时列表过长。
3. 增强商品详情页展示内容，例如显示分类名称和卖家用户名。
4. 增加订单详情页，展示更完整的交易信息。
5. 对管理员页面增加更多筛选和搜索功能。
6. 增加图片删除和图片替换功能。
7. 增强表单校验，例如手机号格式、邮箱格式校验。
8. 整理测试截图和接口测试记录。
9. 补充部署说明，方便后续上线或演示。

## 13. 项目运行注意事项

1. 启动前端前，需要先启动后端服务。
2. 后端服务默认地址为 `http://127.0.0.1:8000`。
3. 前端服务默认地址为 `http://localhost:5173`。
4. 商品发布后默认是待审核状态，需要管理员审核通过后才会显示在首页。
5. 上传图片后，前端通过 `http://127.0.0.1:8000 + image_url` 拼接完整图片地址。
6. `.env` 文件中包含数据库密码，不建议上传到公开仓库。
7. 如果修改了用户密码，需要使用新密码重新登录。
8. 如果普通用户无法访问管理员页面，属于正常权限限制。

