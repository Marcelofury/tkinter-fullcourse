# 🚀 Quick Start Guide

## Start Learning Tkinter Now!

### Step 1: Verify Python Installation

Open terminal and check if Python is installed:
```bash
python3 --version
```

Should show Python 3.x

### Step 2: Test Tkinter

Run this test:
```bash
python3 -c "import tkinter as tk; print('Tkinter version:', tk.TkVersion)"
```

If you see a version number, you're ready!

### Step 3: Run Your First Program

Navigate to lesson 1:
```bash
cd lessons/01_introduction
python3 01_first_window.py
```

You should see a window appear! 🎉

## Learning Path

### Week 1: Foundations
- **Day 1-2**: Lesson 1 - Introduction
- **Day 3-4**: Lesson 2 - Widgets Basics
- **Day 5-6**: Lesson 3 - Geometry Managers
- **Day 7**: Review and practice

### Week 2: Interaction & Styling
- **Day 1-3**: Lesson 4 - Events & Bindings
- **Day 4-6**: Lesson 5 - Styling & Themes
- **Day 7**: Build a mini-project

### Week 3-4: Intermediate
- Lessons 6-10
- Practice exercises
- Build medium projects

### Week 5-6: Advanced
- Lessons 11-15
- Advanced techniques
- Build complex applications

### Week 7-8: Master Projects
- Complete all 5 final projects
- Customize and extend them
- Build your own application

## Daily Practice Routine

1. **Read** (15 min): Study lesson material
2. **Run** (10 min): Execute all examples
3. **Modify** (20 min): Change code and experiment
4. **Build** (30 min): Complete exercises
5. **Review** (10 min): Document what you learned

## Tips for Success

### DO:
✅ Type all code yourself (don't copy-paste)
✅ Experiment with values and options
✅ Break things intentionally to learn
✅ Complete exercises before moving on
✅ Build your own mini-projects
✅ Read error messages carefully

### DON'T:
❌ Skip exercises
❌ Rush through lessons
❌ Just read without coding
❌ Give up when code doesn't work
❌ Move forward without understanding

## Common Issues & Solutions

### Issue: "tkinter not found"
**Solution**: 
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **macOS**: Tkinter should be included
- **Windows**: Reinstall Python with "tcl/tk" option

### Issue: Window doesn't appear
**Solution**: 
- Check if `root.mainloop()` is called
- Ensure no errors before mainloop
- Try `root.update()` before mainloop

### Issue: Widget doesn't show
**Solution**:
- Did you call `.pack()`, `.grid()`, or `.place()`?
- Check if widget is created in correct parent
- Verify geometry manager is consistent

## Resources

- **Official Docs**: https://docs.python.org/3/library/tkinter.html
- **TkDocs**: https://tkdocs.com/
- **Effbot**: http://effbot.org/tkinterbook/

## Getting Help

When stuck:
1. Read the error message carefully
2. Check the lesson's README
3. Review similar examples
4. Search the error online
5. Experiment with simpler code first

## Your First Challenge

After completing Lesson 1-3, build a simple calculator with:
- Number buttons (0-9)
- Operation buttons (+, -, *, /)
- Display showing current number
- Clear button

Use Grid geometry manager!

---

**Ready? Start with Lesson 1!** → `lessons/01_introduction/`
