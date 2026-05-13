from utils import cognito_utils


class Exporter:
    def __init__(self, client, config):
        self.client = client
        self.config = config

    def list_all_accounts(self):
        params = {
            "UserPoolId": self.config["user_pool"],
            "Limit": 60
        }

        result = []
        pagination_token = None
        while True:
            if pagination_token:
                params["PaginationToken"] = pagination_token

            response = self.client.list_users(**params)
            users = response.get("Users", [])
            for user in users:
                username = user.get("Username", "")
                if username == "":
                    continue
                parsed = cognito_utils.extract_user_response(user)
                result.append(parsed)
            pagination_token = response.get("PaginationToken")
            if not pagination_token:
                break

        return result
