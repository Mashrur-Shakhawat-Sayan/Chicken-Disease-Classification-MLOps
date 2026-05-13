from src.cnnClassifier.utils.common import read_yaml
from src.cnnClassifier.constants import CONFIG_FILE_PATH

config = read_yaml(CONFIG_FILE_PATH)

print(config)