import os

from django.contrib.auth import get_user_model
from django.core.mail import EmailMultiAlternatives
from django.template.loader import get_template

from configs.celery import app
from core.services.jwt_service import JWTService, ResetPasswordToken

from apps.listing.models import ListingModel
from apps.user.choices import RoleChoice

UserModel = get_user_model()

class EmailService:
    @staticmethod
    @app.task
    def __send_email( to:str, template_name: str, context: dict, subject:str) -> None:
        template = get_template(template_name)
        content = template.render(context)

        msg= EmailMultiAlternatives(
            to = [to],
            from_email = os.environ.get('EMAIL_HOST_USER'),
            subject = subject
        )
        msg.attach_alternative(content, "text/html")
        msg.send()

    @classmethod
    def change_password(cls, user):
        token = JWTService.create_token(user, ResetPasswordToken)
        cls.__send_email.delay(
            to = user.email,
            template_name = 'password_change.html',
            context = {'name': user.profile.name, 'token': str(token)},
            subject = 'Змінити пароль',
        )

    @staticmethod
    @app.task
    def send_email_to_manager(listing_id):
        listing = ListingModel.objects.get(id=listing_id)
        managers = UserModel.objects.filter(global_role=RoleChoice.MANAGER)
        for manager in managers:
            EmailService.__send_email.delay(
                to=manager.email,
                template_name='management_complaint.html',
                context={'name': listing.user.profile.name, 'surname': listing.user.profile.surname, 'id': listing_id, 'text': listing.description},
                subject='Оголошення потребує ручної модерації'

            )
