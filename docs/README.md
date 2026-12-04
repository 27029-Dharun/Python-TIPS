#
# 🎯 Python 🐍 Starter Repo
🔰 This folder contains all the documentation related to this starter repo with the required assets.

🔰1️⃣ While creating new repo add the “Python_Starter_Repo” template repository

<kbd>
<img src="./assets/images/create-repo-01.png" height="280">
</kbd>

.

🔰2️⃣ Include all the branches of template repository and name your repository. Then click "create repository"

<kbd>
<img src="./assets/images/create-repo-02.png" height="600">
</kbd>

.

🔰3️⃣ Now you have successfully created the repository using python template repository

🔰4️⃣ Add all the git hook scripts available inside docs folder to your local .git/hooks folder. Refer - [git hooks](./git%20hooks.md)

🔰5️⃣ After adding git hook scripts, install "uv" in your local system using the below command.

    pip install uv

🔰6️⃣ After installing "uv", create a virtual environment of the current repo and install packages from `pyproject.toml`.

    uv sync

🔰7️⃣ After creating virtual environment, activate your virtual environment using below command. Always remember to activate virtual environment while coding.

    .venv\Scripts\activate.bat

🔰8️⃣ If you want to deactivate the virtual environment, the give the below command in your terminal or cmd.

    .venv\Scripts\deactivate.bat
 
🔰9️⃣ If you want to add any dependency to developement, then use the below command to add that dependency.

    uv add <package-name> --group dev

🔰1️⃣0️⃣ If you want to add any dependency to test, then use the below command to add that dependency.

    uv add <package-name> --group test

🔰1️⃣1️⃣ Now you are good to start with your assignments. Happy Coding ;)

#
#  🧐🧐 Please Note 🧐🧐

🔰1️⃣ Create a branch from main for each assignments (or) create develop branch from main branch and create branches for each assignments from develop branch (as instructed by your mentors)

🔰2️⃣ Place all you assignment files inside "src" folder.

🔰3️⃣ Place all your unit testing files inside "tests/unit" folder.

🔰4️⃣ After adding your assignment files raise PR to main or develop branch (as instructed by your mentors)

🔰5️⃣ If all the validation is success you can merge to main or develop branch (as instructed by your mentors)

🔰6️⃣ Please go through git branch naming and commit message guidelines for better understanding. Refer - [guidelines](./guidelines%20for%20git.md)

🔰7️⃣ Always check you code with Python Coding Standards and Guidelines. Refer - [coding guidelines](./python_bestpratices.md)

🔰8️⃣ Always check your code with linters before pushing it to the repository using below commands,

**ruff**

    ruff check <folder-name> --fix

**Ty**

    ty check

🔰9️⃣ Install the VSCode Extensions from the Recommended Section
* Python
* Python Debugger
* Pylance
* Jupyter
* Ruff
* ty
* Flake8
* autoDocstring - Python Docstring Generator