import torch

print("torch version:", torch.__version__)
print("cuda available:", torch.cuda.is_available())
print("cuda version (torch):", torch.version.cuda)
print("cuDNN:", torch.backends.cudnn.version())
print("gpu count:", torch.cuda.device_count())

import sys
import torch

print("Python executable:", sys.executable)
print("Torch location:", torch.__file__)
print("CUDA available:", torch.cuda.is_available())

print("This is a new code_1")