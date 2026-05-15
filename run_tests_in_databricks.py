# Databricks notebook source
!cp ./requirements.txt ~/.
%pip install -r ~/requirements.txt

# COMMAND ----------

dbutils.library.restartPython()


# COMMAND ----------

import os
import sys

import pytest

# COMMAND ----------

# Run all tests in the repository root.
notebook_path = dbutils.notebook.entry_point.getDbutils().notebook().getContext().notebookPath().get()
repo_root = os.path.dirname(notebook_path)
os.chdir(f'/Workspace/{repo_root}')

# COMMAND ----------

# Skip writing pyc files on a readonly filesystem.
sys.dont_write_bytecode = True

retcode = pytest.main([".", "-p", "no:cacheprovider","-p","no:spark"])

# Fail the cell execution if we have any test failures.
assert retcode == 0, 'The pytest invocation failed. See the log above for details.'

# COMMAND ----------


