0. update the pip
To update, run: python.exe -m pip install --upgrade pip

1. Create the Environment Run this command in your project terminal to create the venv folder.

Command: python -m venv venv (Note: On Mac/Linux, use python3 -m venv venv if the above doesn't work)

2. Activate the Environment Run this to enter the environment. You must do this every time you open a new terminal.

Windows: .\venv\Scripts\activate

Mac / Linux: source venv/bin/activate

3. Install Packages Run this only when you see the (venv) tag in your terminal.

Command: pip install apache-beam

4. Deactivate Run this to exit the environment and return to your global Python.

Command: deactivate

5. Delete (Permanent) Run this to permanently remove the environment and all installed libraries.

      Step 1: deactivate (Make sure it's not running).

      Step 2 (Windows): rmdir /s /q venv

      Step 2 (Mac/Linux): rm -rf venv