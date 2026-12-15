import subprocess
import sys

# Try to install tree-sitter-vb-dotnet package
try:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "tree-sitter-vb-dotnet"])
    print("Installation successful")
except subprocess.CalledProcessError as e:
    print(f"Installation failed: {e}")
    # Try alternative approach
try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "graphifyy[vbnet]"])
        print("graphifyy installation successful")
    except subprocess.CalledProcessError as e:
        print(f"graphifyy installation failed: {e}")