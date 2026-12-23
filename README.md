\# MyBlog



一个基于 Django 5 的个人博客系统，支持用户注册登录、文章撰写与发布、作者权限控制、搜索分页，并已部署到 Render。



\- 在线地址：https://wade-blog.onrender.com

\- 源码地址：https://github.com/tanx14660-a11y/myblog



\## 功能



\- 用户注册、登录、退出

\- 文章创建、编辑、删除

\- 草稿 / 已发布状态

\- 首页只显示已发布文章

\- 只有作者能编辑、删除自己的文章

\- 搜索标题和正文

\- 文章列表分页

\- Django Admin 后台管理

\- 核心业务单元测试



\## 技术栈



\- Python 3.11

\- Django 5.2 LTS

\- SQLite

\- Bootstrap 5

\- WhiteNoise

\- Gunicorn

\- Render

\- Git / GitHub



\## 本地运行



```bash

python -m venv .venv

.venv\\Scripts\\activate



python -m pip install -r requirements.txt

python manage.py migrate

python manage.py createsuperuser

python manage.py runserver
## 截图

后续补充项目截图。
