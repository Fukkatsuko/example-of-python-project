from src.api.clients.base_client import BaseClient


class SecondSourceClient(BaseClient):

    # --- For user ---
    def register_user(self, payload: dict):
        return self.post("/users", json=payload)

    def login(self, email, password):
        payload = {"user": {"email": email, "password": password}}
        response = self.post("/users/login", json=payload)
        if response.status_code == 200:
            token = response.json()["user"]["token"]
            self.session.headers.update({'Authorization': f'Token {token}'})
        return response

    def get_current_user(self):
        return self.get(f"/user")

    # --- For article ---

    def create_article(self, data):
        return self.post("/articles", json=data)

    def delete_article(self, slug):
        return self.delete(f"/articles/{slug}")

    def get_article(self, slug):
        return self.get(f"/articles/{slug}")

    def get_comments(self, slug):
        return self.get(f"/articles/{slug}/comments")
