# Section 1: What is GitHub?

## 🎯 What You'll Learn

By the end of this section, you'll understand:
- What version control is and why it matters
- What a repository is
- How branches work
- What a commit is
- How collaboration happens on GitHub
- Why this all matters in real development

---

## 📖 The Basics: What is Version Control?

Imagine you're writing a story in a document. You send it to a friend for feedback, and they make changes. Now you have two versions:
- Your original
- Your friend's edited version

Who has the "correct" version? How do you merge their ideas with yours? It gets messy fast.

**Version control** solves this. It's a system that:
- Tracks every change made to files
- Records *who* made the change and *when*
- Lets you go back to any previous version
- Lets multiple people work on the same project without stepping on each other's toes

**GitHub** is a platform built on top of Git (a version control system) that makes this collaboration easy and visual.

---

## ☕ The Cafe Analogy

Let's use an analogy that'll come up throughout this guide:

Think of GitHub like a **cafe's order history system**:

- **Repository** = The cafe's entire order book
- **Branch** = A copy of the order book where one barista (you) makes changes
- **Commit** = Writing down a change: "Added 2 espresso shots, removed sugar"
- **Pull Request** = Saying "Hey, I think my improved order should replace the original"
- **Main** = The "official" order book everyone uses

When you want to suggest a change:
1. You make a copy of the order book (create a branch)
2. You write down your changes (make commits)
3. You ask the manager to review (create a pull request)
4. Once approved, your changes become part of the official book (merge to main)

Everyone always knows what's happening, and you can always go back to an old recipe if something goes wrong.

---

## 🔑 Key Concepts

### **Repository (Repo)**
A repository is a folder that contains:
- All your project files
- A complete history of every change (the `.git` folder)
- Configuration files (like `.github/workflows/` for automation)

Think: The cafe's entire order system + archive.

**Real example:** This repo you're reading is a GitHub repository.

---

### **Branches**
A branch is an independent copy of your code where you can make changes without affecting the original.

The default branch is usually called `main` — this is the "official" version.

When you want to add a feature, you:
1. Create a new branch: `git checkout -b feature/my-feature`
2. Make changes on that branch
3. Create a **Pull Request** to merge it back to `main`

**Real example:** This guide is being written on the `my-github-journey` branch, keeping `main` clean.

---

### **Commits**
A commit is a "snapshot" of your changes. Each commit has:
- **What changed** (the files you modified)
- **Who changed it** (your name/username)
- **When** (timestamp)
- **A message** explaining why (e.g., "Fixed login bug" or "Added user authentication")

Good commits are small and focused. One feature = one commit (or a few related commits).

**Real example:**
```
commit 6d418491f57a719a78b75834cdbfa52349c632cd
Author: Kaine-source <email>
Date:   Sun Aug 24 10:23:23 2026 +0000

    Add lint job to CI workflow
    
    Added ruff check to GitHub Actions to catch style issues early.
```

---

### **Pull Requests (PRs)**
A Pull Request says: "I've made changes on my branch. Please review them and merge them to `main` if they look good."

This is where collaboration happens:
- Team members review your code
- They can comment, suggest changes, or approve
- Once approved, you merge the PR

**Real example:** PR #3 in this repo added a lint job to the CI workflow.

---

## 💡 How It All Works Together

Here's the typical GitHub workflow:

```
1. You clone (download) a repository
   git clone https://github.com/username/repo.git

2. You create a branch for your feature
   git checkout -b feature/add-login

3. You make changes and commit them
   git add .
   git commit -m "Add login form"
   git commit -m "Add password validation"

4. You push to GitHub
   git push origin feature/add-login

5. You open a Pull Request on GitHub
   (Click "Compare & pull request")

6. Team reviews your changes

7. Once approved, you merge to main
   (Click "Merge pull request")

8. Your feature is now part of the official codebase
```

---

## 🔍 Real-World Example

Let's say you're working on a team project. Here's what happens:

**Day 1:**
- Developer A creates branch `feature/user-auth`
- Developer B creates branch `feature/dashboard`
- They work independently without interfering with each other

**Day 2:**
- Developer A finishes, opens PR #42: "Add user authentication"
- Team reviews, approves
- Developer A merges to `main`

**Day 3:**
- Developer B's changes on `dashboard` now need to work with the new auth system
- They update their branch with the latest `main` code
- They test, then open PR #43

This workflow keeps everything organized and traceable.

---

## 💻 Small Code Example

Here's a simple Python file you might commit to GitHub:

```python
# examples/01-simple-commit.py
# This is a simple example of code you'd track in version control

def greet(name):
    """A simple greeting function."""
    return f"Hello, {name}! Welcome to GitHub."

# First commit message: "Add greet function"
# Second commit message: "Add docstring for clarity"
# Third commit message: "Add type hints" (if you upgrade it later)

# Each of these is tracked separately, so you can see the evolution
```

The real power: if someone breaks something later, you can see exactly what changed and when.

---

## 🎓 Key Takeaways

✅ **Version control** tracks changes to files over time  
✅ **GitHub** is a platform that makes collaboration easy  
✅ **Repositories** store your project + history  
✅ **Branches** let you work independently  
✅ **Commits** are snapshots of your changes  
✅ **Pull Requests** are how changes get reviewed and merged  
✅ **Main branch** is the "official" version  

---

## 📚 Resources & Further Reading

- [GitHub Glossary](https://docs.github.com/en/get-started/quickstart/github-glossary) – Official definitions
- [Hello World](https://docs.github.com/en/get-started/quickstart/hello-world) – GitHub's beginner tutorial
- [Understanding the GitHub Flow](https://guides.github.com/introduction/flow/) – Visual guide to the workflow
- [Git Handbook](https://guides.github.com/introduction/git-handbook/) – Git fundamentals

---

## 🚀 Next Step

Now that you understand **what GitHub is**, let's explore **who's helping you use it**.

→ **[Go to Section 2: GitHub Copilot Explained](./2-copilot-explained.md)**

---

**Questions?** Open an Issue and ask! (That's using GitHub for its intended purpose 😉)
