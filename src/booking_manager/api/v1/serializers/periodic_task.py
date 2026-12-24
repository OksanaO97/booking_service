import json
from django_celery_beat.models import PeriodicTask
from rest_framework import serializers

ALLOWED_TASKS = [
    ('booking_manager.tasks.check_bookings', 'Проверка неподтвержденных истекших бронирований'),
    ('booking_manager.tasks.booking_report', 'Сводка бронирований'),
    ('booking_manager.tasks.send_reminders', 'Напоминание о визите за 24 часа'),
                 ]


class PeriodicTaskSerializer(serializers.ModelSerializer):
    task = serializers.ChoiceField(choices=ALLOWED_TASKS)


    class Meta:
        model = PeriodicTask
        fields = [
            'id',
            'name',
            'task',
            'crontab',
            'interval',
            'args',
            'kwargs',
            'enabled',
            'last_run_at',
            'date_changed',
        ]
        read_only_fields = ['last_run_at', 'date_changed']


    def validate_args(self, value):
        try:
            parsed = json.loads(value)
        except (TypeError, json.JSONDecodeError):
            raise serializers.ValidationError('Поле args должно быть валидной JSON-строкой (например, []).')
        if not isinstance(parsed, list):
            raise serializers.ValidationError('Поле args должно содержать JSON-список (например, [1, 2]).')
        return value


    def validate_kwargs(self, value):
        try:
            parsed = json.loads(value)
        except (TypeError, json.JSONDecodeError):
            raise serializers.ValidationError('Поле kwargs должно быть валидной JSON-строкой (например, {}).')
        if not isinstance(parsed, dict):
            raise serializers.ValidationError('Поле kwargs должно содержать JSON-словарь (например, {"key": "value"}).')
        return value


    def validate(self, attrs):
        interval = attrs.get('interval', getattr(self.instance, 'interval', None))
        crontab = attrs.get('crontab', getattr(self.instance, 'crontab', None))

        if not interval and not crontab:
            raise serializers.ValidationError('Необходимо указать расписание: либо interval, либо crontab.')
        if interval and crontab:
            raise serializers.ValidationError(
                'Нельзя указывать одновременно и interval, и crontab. Выберите что-то одно.')

        return attrs

