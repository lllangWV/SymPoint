#python3 setup.py install
from setuptools import setup
from torch.utils.cpp_extension import BuildExtension, CUDAExtension
import os
from pathlib import Path
from distutils.sysconfig import get_config_vars

PROJECT_ROOT = Path(__file__).parent
POINTOPS_ROOT = PROJECT_ROOT / 'src' / 'sympoint' / 'ops' / 'pointops'

(opt,) = get_config_vars('OPT')
os.environ['OPT'] = " ".join(
    flag for flag in opt.split() if flag != '-Wstrict-prototypes'
)

setup(
    name='sympoint',
    author='Hengshuang Zhao',
    ext_modules=[
        CUDAExtension('pointops', [
            'src/sympoint/ops/pointops/src/pointops_api.cpp',
            'src/sympoint/ops/pointops/src/knnquery/knnquery_cuda.cpp',
            'src/sympoint/ops/pointops/src/knnquery/knnquery_cuda_kernel.cu',
            'src/sympoint/ops/pointops/src/sampling/sampling_cuda.cpp',
            'src/sympoint/ops/pointops/src/sampling/sampling_cuda_kernel.cu',
            'src/sympoint/ops/pointops/src/grouping/grouping_cuda.cpp',
            'src/sympoint/ops/pointops/src/grouping/grouping_cuda_kernel.cu',
            'src/sympoint/ops/pointops/src/interpolation/interpolation_cuda.cpp',
            'src/sympoint/ops/pointops/src/interpolation/interpolation_cuda_kernel.cu',
            'src/sympoint/ops/pointops/src/subtraction/subtraction_cuda.cpp',
            'src/sympoint/ops/pointops/src/subtraction/subtraction_cuda_kernel.cu',
            'src/sympoint/ops/pointops/src/aggregation/aggregation_cuda.cpp',
            'src/sympoint/ops/pointops/src/aggregation/aggregation_cuda_kernel.cu',
            ],
        extra_compile_args={'cxx': ['-g'], 'nvcc': ['-O2']}
        )
    ],
    cmdclass={'build_ext': BuildExtension}
)
