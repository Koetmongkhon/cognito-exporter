import os
from dotenv import load_dotenv


class Config:
    def __init__(self):
        load_dotenv()
        self.default_config = {
            "region": os.getenv("AWS_REGION", "ap-southeast-1"),
            "access_key": os.getenv("AWS_ACCESS_KEY", ""),
            "secret_key": os.getenv("AWS_SECRET_KEY", ""),
            "client_id": os.getenv("CLIENT_ID", ""),
        }
        pass

    def get_exporter_config(self):
        cfg = self.default_config.copy()
        cfg["user_pool"] = os.getenv("USER_POOL_ID", "")
        cfg["domain"] = os.getenv("USER_DOMAIN", "")
        return cfg
