import os, sys, glob
path_current = os.path.dirname(__file__)
sys.path.insert(0, path_current)

from dagfactory import load_yaml_dags

# load_yaml_dags(
#     globals_dict=globals(),
#     config_filepath='/opt/airflow/dags/yaml/sample_dag.yaml',
# )

yaml_path = f'{path_current}/yaml/*'
yaml_list = glob.glob(yaml_path)

for file in yaml_list:
    load_yaml_dags(
        globals_dict=globals(),
        config_filepath=file,
    )