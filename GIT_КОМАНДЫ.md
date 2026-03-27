# 🚀 БЫСТРЫЙ ДЕПЛОЙ НА RENDER (3 КОМАНДЫ)

## ✅ ЧЕК-ЛИСТ

- [ ] Есть GitHub аккаунт?
- [ ] Есть Render.com аккаунт?
- [ ] Готов?

---

## 🎯 КОМАНДЫ (копируй и вставь)

### 1️⃣ ИНИЦИАЛИЗИРОВАТЬ GIT

```powershell
git init
git add .
git commit -m "Initial commit - Trudyagin Rent MVP"
```

### 2️⃣ ДОБАВИТЬ GITHUB РЕПОЗИТОРИЙ

```powershell
git branch -M main
git remote add origin https://github.com/ТВОЙ_USERNAME/trudyagin-rent.git
git push -u origin main
```

**⚠️ ЗАМЕНИ `ТВОЙ_USERNAME` НА РЕАЛЬНЫЙ!**

Пример:
```powershell
# Если твой GitHub username "panda":
git remote add origin https://github.com/panda/trudyagin-rent.git
```

### 3️⃣ ОТКРЫТЬ RENDER

Просто открой: https://render.com/dashboard
- Выбери GitHub репозиторий `trudyagin-rent`
- Во всём остальном используй инструкцию в **ДЕПЛОЙ_RENDER.md**

---

## 🔥 ИТОГ

После этого на Render.com:
- ✅ Бот работает 24/7
- ✅ Автоматически обновляется при `git push`
- ✅ Видны все логи
- ✅ Можешь управлять с веб-интерфейса

---

**Что дальше?** Читай **ДЕПЛОЙ_RENDER.md** 📖
