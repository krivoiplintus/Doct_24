import allure
import requests
from test_data.data_provider import DataProvider


class CompanyApi:

    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    @allure.step("Получить код подтверждения для регистрации нового пользователя")
    def get_code_reg(self) -> dict:
        email = DataProvider().get_email()
        body = {
            "email": email,
            "target": "registration"
        }
        response = requests.post(self.base_url + "api/users/confirmation-code/", json=body)
        return response.json()

    @allure.step("Получить код подтверждения для восстановления пароля")
    def get_code_recover_password(self) -> dict:
        email = DataProvider().get_email()
        body = {
            "email": email,
            "target": "password_recovery"
        }
        response = requests.post(self.base_url + "api/users/confirmation-code/", json=body)
        return response.json()

    @allure.step("Регисрация")
    def registration(self, code_reg: int, email: str, password: str, first_name: str, middle_name: str, last_name: str) -> requests.Response:
        self.code_reg = code_reg
        self.email = email
        self.password = password
        self.first_name = first_name
        self.middle_name = middle_name
        self.last_name = last_name
        body = {
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "middle_name": self.middle_name,
            "theme": "light",
            "is_subscribed_to_newsletter": True,
            "code": self.code_reg,
            "password": self.password
        }
        responses = requests.post(self.base_url + "api/users/registration/", json=body)
        return responses

    @allure.step("Авторизация")
    def authorization(self) -> dict:
        self.email = DataProvider().get_email()
        self.password = DataProvider().get_password()
        body = {
            "email": self.email,
            "password": self.password
        }
        responses = requests.post(self.base_url + "api/users/login/", json=body)
        return responses.json()

    @allure.step("Обновление токена")
    def refresh_token(self, refresh: str) -> dict:
        self.refresh = refresh
        body = {
            "refresh": self.refresh
        }
        responses = requests.post(self.base_url + "api/users/refresh-token/", json=body)
        return responses.json()

    @allure.step("Получить информацию о пользователе")
    def get_user_information(self, token: str) -> dict:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/users/me/", headers=headers)
        return responses.json()

    @allure.step("Обновить информацию о пользователе")
    def update_user_information(self, token: str, avatar: str, first_name: str, middle_name: str, last_name: str) -> requests.Response:
        self.token = token
        self.avatar = avatar
        self.first_name = first_name
        self.middle_name = middle_name
        self.last_name = last_name
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        body = {
            "first_name": self.first_name,
            "middle_name": self.middle_name,
            "last_name": self.last_name,
            "avatar": self.avatar,
            "theme": "light",
            "is_subscribed_to_newsletter": False,
            "phone": "+79123456789"
        }
        responses = requests.patch(self.base_url + "api/users/me/", headers=headers, json=body)
        return responses

    @allure.step("Обновить пароль")
    def update_password(self, token: str, password: str, new_password: str) -> requests.Response:
        self.token = token
        self.password = password
        self.new_password = new_password
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        body = {
            "old_password": self.password,
            "new_password": self.new_password
        }
        responses = requests.post(self.base_url + "api/users/me/password/", json=body, headers=headers)
        return responses

    @allure.step("Восстановление пароля")
    def recover_password(self, code_recover: int, new_password: str) -> requests.Response:
        self.code_recover = code_recover
        self.new_password = new_password
        body = {
            "new_password": self.new_password,
            "code": self.code_recover
        }
        responses = requests.post(self.base_url + "api/users/password-recovery/", json=body)
        return responses

    @allure.step("Получить список тарифов")
    def get_list_of_tariffs(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/tariffs/", headers=headers)
        return responses

    @allure.step("Получить информацию 'О нас'")
    def get_info_about_us(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/info/about-us", headers=headers)
        return responses

    @allure.step("Получить контакты")
    def get_info_contacts(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/info/contacts", headers=headers)
        return responses

    @allure.step("Получить ссылки на социальные сети")
    def get_info_social_networks(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/info/social-networks", headers=headers)
        return responses

    @allure.step("Получить документы")
    def get_info_documents(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/info/documents", headers=headers)
        return responses

    @allure.step("Получить список категорий")
    def get_legal_reference_book_list_of_categories(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/info/documents", headers=headers)
        return responses

    @allure.step("Получить категорию по id")
    def get_legal_reference_book_category_by_id(self, token: str, category_id: int) -> requests.Response:
        self.token = token
        self.category_id = category_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/reference/categories/{self.category_id}/", headers=headers)
        return responses

    @allure.step("Поиск по категории и ключевой фразе")
    def get_legal_reference_book_search_documents_by_category(self, token: str, category_id: int, search_data: str) -> requests.Response:
        self.token = token
        self.category_id = category_id
        self.search_data = search_data
        my_params = {
            "category": self.category_id,
            "search": self.search_data
        }
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/reference/documents/", headers=headers, params=my_params)
        return responses

    @allure.step("Получить список часто задоваемых вопросов")
    def feedback_get_list_faq(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/feedback/faq/", headers=headers)
        return responses

    @allure.step("Получить список параметров для поиска судебной практики")
    def court_practice_get_list_choices(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/court_practice/choices/", headers=headers)
        return responses

    @allure.step("Получить список категорий")
    def get_legal_documents_list_of_categories(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/legal_documents/categories/", headers=headers)
        return responses

    @allure.step("Получить категорию по id")
    def get_legal_documents_category_by_id(self, token: str, category_id: int) -> requests.Response:
        self.token = token
        self.category_id = category_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/legal_documents/categories/{self.category_id}/", headers=headers)
        return responses

    @allure.step("Поиск по категории и ключевой фразе")
    def get_legal_documents_search_documents_by_category(self, token: str, category_id: int, search_data: str) -> requests.Response:
        self.token = token
        self.category_id = category_id
        self.search_data = search_data
        my_params = {
            "category": self.category_id,
            "search": self.search_data
        }
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/legal_documents/documents/", headers=headers, params=my_params)
        return responses

    @allure.step("Получить документ по id")
    def get_legal_documents_document_by_id(self, token: str, document_id: int) -> requests.Response:
        self.token = token
        self.document_id = document_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/legal_documents/documents/{self.document_id}/", headers=headers)
        return responses

    @allure.step("Получить ссылку на документ по id")
    def get_legal_documents_document_download_by_id(self, token: str, document_id: int) -> requests.Response:
        self.token = token
        self.document_id = document_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/legal_documents/documents/{self.document_id}/download/", headers=headers)
        return responses

    @allure.step("Получить документ в PDF по id")
    def get_legal_documents_document_view_by_id(self, token: str, document_id: int) -> requests.Response:
        self.token = token
        self.document_id = document_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/legal_documents/documents/{self.document_id}/view/", headers=headers)
        return responses

    @allure.step("Получить список новостей")
    def get_news_list(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/news/", headers=headers)
        return responses

    @allure.step("Получить новость по id")
    def get_news_by_id(self, token: str, news_id: int) -> requests.Response:
        self.token = token
        self.news_id = news_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/news/{self.news_id}/", headers=headers)
        return responses

    @allure.step("Добавить в избранное новость по id")
    def add_news_to_favorites_by_id(self, token: str, news_id: int) -> requests.Response:
        self.token = token
        self.news_id = news_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.post(f"{self.base_url}api/news/{self.news_id}/favorite/", headers=headers)
        return responses

    @allure.step("Удалить из избранного новость по id")
    def delete_news_to_favorites_by_id(self, token: str, news_id: int) -> requests.Response:
        self.token = token
        self.news_id = news_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.delete(f"{self.base_url}api/news/{self.news_id}/favorite/", headers=headers)
        return responses

    @allure.step("Добавить новость в скрытые по id")
    def add_news_to_hide_by_id(self, token: str, news_id: int) -> requests.Response:
        self.token = token
        self.news_id = news_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.post(f"{self.base_url}api/news/{self.news_id}/hide_news/", headers=headers)
        return responses

    @allure.step("Удалить новость из скрытых по id")
    def delete_news_to_hide_by_id(self, token: str, news_id: int) -> requests.Response:
        self.token = token
        self.news_id = news_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.delete(f"{self.base_url}api/news/{self.news_id}/hide_news/", headers=headers)
        return responses

    @allure.step("Получить список категорий новостей")
    def get_news_list_of_category(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/newssphere/", headers=headers)
        return responses

    @allure.step("Получить категорию новостей по id")
    def get_news_category_by_id(self, token: str, news_category_id: int) -> requests.Response:
        self.token = token
        self.news_category_id = news_category_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/newssphere/{news_category_id}/", headers=headers)
        return responses

    @allure.step("Получить список уведомлений")
    def get_notification_users_list(self, token: str) -> dict:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/notifications/", headers=headers)
        return responses.json()

    @allure.step("Отметить уведомление как прочитанное по id")
    def notification_users_mark_as_read_by_id(self, token: str, notification_users_id: int) -> requests.Response:
        self.token = token
        self.notification_users_id = notification_users_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/notifications/{notification_users_id}/", headers=headers)
        return responses

    @allure.step("Отметить все уведомления как прочитанные")
    def notification_users_all_mark_as_read(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(f"{self.base_url}api/notifications/read-all/", headers=headers)
        return responses

    @allure.step("Удалить уведомление по id")
    def notification_users_delete_by_id(self, token: str, notification_users_id: int) -> requests.Response:
        self.token = token
        self.notification_users_id = notification_users_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.delete(f"{self.base_url}api/notifications/{notification_users_id}/", headers=headers)
        return responses

    @allure.step("Удалить все уведомления")
    def notification_users_all_delete(self, token: str) -> requests.Response:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.delete(f"{self.base_url}api/notifications/delete_all/", headers=headers)
        return responses

    @allure.step("Получить список избранных уведомлений")
    def get_notification_favorite_list(self, token: str) -> dict:
        self.token = token
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.get(self.base_url + "api/notifications/favorite/", headers=headers)
        return responses.json()

    @allure.step("Отметить уведомление как избранное по id")
    def notification_favorite_mark_by_id(self, token: str, notification_users_id: int) -> requests.Response:
        self.token = token
        self.notification_users_id = notification_users_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.patch(f"{self.base_url}api/notifications/favorite/{notification_users_id}/", headers=headers)
        return responses

    @allure.step("Удалить уведомление из избранных по id")
    def notification_favorite_delete_by_id(self, token: str, notification_users_id: int) -> requests.Response:
        self.token = token
        self.notification_users_id = notification_users_id
        headers = {
            'Authorization': f'Bearer {self.token}'
        }
        responses = requests.delete(f"{self.base_url}api/notifications/favorite/{notification_users_id}/", headers=headers)
        return responses
