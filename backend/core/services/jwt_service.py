from typing import Type

from django.contrib.auth import get_user_model

from rest_framework.generics import get_object_or_404

from core.enums.action_token_enum import ActionTokenEnum
from core.exceptions.jwt_exception import JWTException

from rest_framework_simplejwt.tokens import BlacklistMixin, Token

UserModel = get_user_model()
BaseActionTokenClassType = Type[BlacklistMixin | Token]

class ActionToken(BlacklistMixin, Token):
    pass


class ResetPasswordToken(ActionToken):
    token_type= ActionTokenEnum.RESET_PASSWORD.token_type
    lifetime = ActionTokenEnum.RESET_PASSWORD.lifetime

class JWTService:
    @staticmethod
    def create_token(user, token_type: BaseActionTokenClassType):
        return token_type.for_user(user)

    @staticmethod
    def validate_token(token, token_type: BaseActionTokenClassType):

        try:
            token_res = token_type(token)
            token_res.check_blacklist()
        except Exception:
            raise JWTException

        token_res.blacklist()
        user_id = token_res.payload.get('user_id')
        user = get_object_or_404(UserModel, pk=user_id)
        return user
