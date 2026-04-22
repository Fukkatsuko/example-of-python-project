from faker import Faker

from src.api.models.second_source.article_model import ArticleModel
from src.api.models.second_source.user_model import SecondSourceUserModel
from src.api.models.first_source.order_model import OrderModel, OrderStatus
from src.api.models.first_source.pet_model import PetModel
from src.api.models.first_source.user_model import FirstSourceUserModel


fake = Faker()


# --- First_source ---

def generate_first_source_user() -> FirstSourceUserModel:

    return FirstSourceUserModel(
        username=fake.user_name(),
        email=fake.email(),
        password=fake.password(length=10),
        first_name=fake.first_name(),
        last_name=fake.last_name(),
        phone=fake.phone_number()
    )


def generate_first_source_pet() -> PetModel:

    return PetModel(
        id=fake.random_int(min=100000, max=999999),
        name=fake.first_name(),
        status='available',
        photo_urls=[fake.image_url()]
    )


def generate_first_source_order(pet_id: int, quantity: int = 1, status: str = OrderStatus.PLACED) -> OrderModel:
    return OrderModel(
        id=fake.random_int(min=1, max=1000),
        pet_id=pet_id,
        quantity=quantity,
        status=status,
        complete=False
    )


# ---  Second source  ---
def generate_second_source_user() -> dict:
    user = SecondSourceUserModel(
        username=fake.user_name(),
        email=fake.email(),
        password=fake.password()
    )
    user_data = user.model_dump(by_alias=True)
    return {"user": user_data}


def generate_second_source_article_data():
    article = ArticleModel(
        title=fake.sentence(),
        description=fake.paragraph(),
        body=fake.text(),
        tagList=[fake.word(), fake.word()]
    )
    return {"article": article.model_dump(by_alias=True)}
