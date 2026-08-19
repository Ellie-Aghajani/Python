# Python

This repository is for keeping a record of my practice notebooks regarding python.

---

## install latest python

Download and install the latest version from [python.org/downloads](https://www.python.org/downloads/), then verify:

```bash
python3 --version
```

## run your app

### In a browser

Install Jupyter and launch the notebooks:

```bash
pip install notebook
jupyter notebook
```

Then open `learningpython-datatypes.ipynb` or `operatorspython.ipynb` in the browser tab that opens.

### In the VS Code terminal

1. Open this folder in VS Code and install the [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).
2. Open the integrated terminal (`` Ctrl+` ``) and install the Jupyter kernel package:

   ```bash
   pip install ipykernel
   ```

3. Open `learningpython-datatypes.ipynb` or `operatorspython.ipynb` in the editor, select a Python kernel in the top-right kernel picker, and run the cells (`Shift+Enter`) directly inside VS Code — no browser tab needed.

### Running app.py

Open the integrated terminal (`` Ctrl+` ``) and run:

```bash
python3 app.py
```
