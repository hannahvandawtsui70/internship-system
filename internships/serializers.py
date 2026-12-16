
from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import InternshipRequest

User = get_user_model()


class StudentSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['username', 'email', 'role']

    def get_role(self, obj):
        return obj.groups.values_list('name', flat=True).first() or 'User'


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest
        fields = [
            'id',
            'student',
            'company_name',
            'position',
            'start_date',
            'end_date',
            'status',
            'created_at',
        ]
        read_only_fields = ['id', 'status', 'created_at']

    def validate(self, attrs):
        start_date = attrs.get(
            'start_date',
            getattr(self.instance, 'start_date', None)
        )
        end_date = attrs.get(
            'end_date',
            getattr(self.instance, 'end_date', None)
        )

        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError(
                "Start date must be earlier than end date."
            )

        return attrs
