# 🚀 发布指南

本文档说明如何将项目发布到GitHub。

## 📋 项目信息

- **仓库名称**: `paper-citation-assistant`
- **GitHub账号**: `ifyou1434358471-bot`
- **项目路径**: `C:\Users\PC\Desktop\312-论文核查\paper-citation-assistant`

---

## 🛠️ 方法1: 使用Git命令行（推荐）

### 步骤1: 初始化Git仓库

```bash
cd "C:\Users\PC\Desktop\312-论文核查\paper-citation-assistant"

# 初始化git
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit: Paper Citation Assistant v1.0.0

- Add citation analyzer module
- Add PDF highlighter module  
- Add report generator module
- Add documentation and examples
- Add tests"
```

### 步骤2: 创建GitHub仓库

**方式A: 通过GitHub网站**
1. 访问 https://github.com/new
2. 输入仓库名: `paper-citation-assistant`
3. 设置为 **Public**
4. 不勾选 "Initialize this repository with a README"
5. 点击 "Create repository"

**方式B: 使用GitHub CLI (gh)**
```bash
# 安装gh: https://cli.github.com/
gh repo create ifyou1434358471-bot/paper-citation-assistant \
  --public \
  --description "智能优化学术论文参考文献引用的Python工具" \
  --source=. \
  --remote=origin \
  --push
```

### 步骤3: 推送代码

```bash
# 添加远程仓库
git remote add origin https://github.com/ifyou1434358471-bot/paper-citation-assistant.git

# 推送代码
git branch -M main
git push -u origin main
```

---

## 🖥️ 方法2: 使用GitHub Desktop

1. **下载安装** GitHub Desktop: https://desktop.github.com/

2. **添加本地仓库**:
   - 打开GitHub Desktop
   - File → Add local repository
   - 选择 `C:\Users\PC\Desktop\312-论文核查\paper-citation-assistant`
   - 点击 "Create repository"

3. **提交更改**:
   - 填写摘要: "Initial commit"
   - 点击 "Commit to main"

4. **发布到GitHub**:
   - 点击 "Publish repository"
   - 输入仓库名: `paper-citation-assistant`
   - 保持 "Keep this code private" **未勾选**
   - 点击 "Publish repository"

---

## 🔄 方法3: 使用VS Code

1. **打开项目**:
   ```bash
   code "C:\Users\PC\Desktop\312-论文核查\paper-citation-assistant"
   ```

2. **初始化Git**:
   - 点击左侧源代码管理图标 (Ctrl+Shift+G)
   - 点击 "Initialize Repository"

3. **提交更改**:
   - 输入提交信息: "Initial commit"
   - 点击 "Commit"

4. **发布到GitHub**:
   - 点击 "Publish Branch"
   - 选择 "Publish to GitHub"
   - 选择 "Public repository"
   - 点击 "Publish"

---

## ✅ 发布后检查清单

- [ ] 访问 https://github.com/ifyou1434358471-bot/paper-citation-assistant
- [ ] 确认所有文件已上传
- [ ] 检查README.md显示正常
- [ ] 添加topics标签 (如: python, academic-paper, pdf, citation)
- [ ] 在GitHub页面给项目一个 ⭐ Star

---

## 🏷️ 创建Release标签（可选）

```bash
# 创建标签
git tag -a v1.0.0 -m "Release version 1.0.0"

# 推送标签
git push origin v1.0.0
```

或在GitHub页面:
1. 进入仓库 → Releases
2. 点击 "Create a new release"
3. 选择标签: v1.0.0
4. 标题: "v1.0.0 - Initial Release"
5. 描述主要功能
6. 点击 "Publish release"

---

## 📝 常见问题

### Q: 推送时提示权限错误？
**A**: 需要配置GitHub认证
```bash
# 方法1: 使用HTTPS + Personal Access Token
git remote set-url origin https://TOKEN@github.com/ifyou1434358471-bot/paper-citation-assistant.git

# 方法2: 使用SSH
git remote set-url origin git@github.com:ifyou1434358471-bot/paper-citation-assistant.git
```

### Q: 如何更新代码？
**A**: 
```bash
git add .
git commit -m "Update description"
git push origin main
```

---

## 📚 相关链接

- GitHub: https://github.com/ifyou1434358471-bot/paper-citation-assistant
- Git文档: https://git-scm.com/doc
- GitHub文档: https://docs.github.com/

---

**🎉 恭喜！您的Skill已成功发布到GitHub！**
