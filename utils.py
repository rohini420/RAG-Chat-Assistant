import os
import yaml

def get_apikey():
    """
    Reads API key from apikeys.yml and returns it.
    """
    # Look for apikeys.yml in the same folder as utils.py
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, "apikeys.yml")

    with open(file_path, 'r') as yamlfile:
        config = yaml.safe_load(yamlfile)
        API_KEY = config.get("openai", {}).get("api_key")

    return API_KEY

if __name__ == "__main__":
    print("API_KEY:", get_apikey())
