from rest_framework import serializers


class RequestCodeSerializer(serializers.Serializer):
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
