from rest_framework import serializers


class BaseModelSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def validate(self, attrs):
        if attrs is None:
            raise serializers.ValidationError("Os dados enviados não podem ser vazios.")
        return attrs
