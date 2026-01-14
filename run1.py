# Refactor code
# -------------
# Not timed (good to get it back within 24 hours)
#
# An intern has provided the code below to update the version number
# within two different files.
# The intern has left and you need to review and improve the code before
# submitting to source control.
#
# Please do not be constrained by the existing code (i.e. you don't have
# to keep the same function names, structure)
# Aim for production quality 'best-practice/clean' code
#
# Original Requirements
# ---------------------
# A script in a build process needs to update the build version number in 2
# locations.
# - The version number will be in an environment variable "BuildNum"
# - The files to be modified will be under "$SourcePath/develop/global/src"
# directory
# - The "SConstruct" file has a line "point=123," (where 123
# (just an example) should be updated with the value of "BuildNum"
# Environment variable)
# - The "VERSION"file has a line "ADLMSDK_VERSION_POINT= 123" (where 123
# (just an example) should be updated with the value of "BuildNum"
# Environment variable)

import os
import re

def update_file_buildnum(filename, pattern, env_var="BuildNum"):
    filepath = os.path.join(os.environ["SourcePath"], "develop", "global", "src", filename)
    with open(filepath, 'r') as f:
        content = f.read()
    
    new_content = re.sub(pattern, lambda m: m.group(0).split('=')[0] + "=" + os.environ[env_var], content)
    
    with open(filepath, 'w') as f:
        f.write(new_content)
    os.chmod(filepath, 0o755)

def update_version():
    """Update the build number in the VERSION file"""
    update_file_buildnum("VERSION", r"ADLMSDK_VERSION_POINT=[\d]+")

def update_sconstruct():
    """Update the build number in the SConstruct file"""
    update_file_buildnum("SConstruct", r"point=[\d]+")

def main():
    update_sconstruct()
    update_version()

if __name__ == "__main__":
    main()
