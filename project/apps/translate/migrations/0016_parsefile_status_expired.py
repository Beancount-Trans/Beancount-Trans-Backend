from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('translate', '0015_formatconfig_auto_provision_assets'),
    ]

    operations = [
        migrations.AlterField(
            model_name='parsefile',
            name='status',
            field=models.CharField(
                choices=[
                    ('unprocessed', '未解析'),
                    ('pending', '待解析'),
                    ('processing', '解析中'),
                    ('pending_review', '待审核'),
                    ('parsed', '已解析'),
                    ('expired', '已过期'),
                    ('failed', '解析失败'),
                    ('cancelled', '取消解析'),
                ],
                default='unprocessed',
                max_length=20,
            ),
        ),
    ]
