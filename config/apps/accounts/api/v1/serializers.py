from rest_framework import serializers


"""
        Notice:
        Can also use ModelSerializer
"""


class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    name = serializers.CharField()


class SignInSerializer(serializers.Serializer):
    email = serializers.EmailField()


class VerifyCodeSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(
        min_length=6,
        max_length=6,
        trim_whitespace=True
    )

    def validate_code(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                'Code must contain only digits.'
            )
        return value


class ChangeNameSerializer(serializers.Serializer):
    name = serializers.CharField()
