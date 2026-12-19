from django.db import migrations, models
from django.db.models import Value
from django.db.models.functions import Concat, Trim


def combine_helper_names(apps, schema_editor):
    helper = apps.get_model("registration", "Helper")
    helper.objects.using(schema_editor.connection.alias).update(name=Trim(Concat("firstname", Value(" "), "surname")))


class Migration(migrations.Migration):
    dependencies = [
        ("registration", "0071_delete_corona_app"),
    ]

    operations = [
        migrations.AddField(
            model_name="helper",
            name="name",
            field=models.CharField(default="", max_length=401, verbose_name="Name"),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="helper",
            name="pronouns",
            field=models.CharField(blank=True, max_length=200, verbose_name="Pronouns"),
        ),
        migrations.AddField(
            model_name="helper",
            name="organisation",
            field=models.CharField(blank=True, max_length=200, verbose_name="Organisation"),
        ),
        # The original name-part boundary cannot be recovered after combining the fields.
        migrations.RunPython(combine_helper_names),
        migrations.AlterModelOptions(name="helper", options={"ordering": ["event", "name"]}),
        migrations.RemoveField(model_name="helper", name="firstname"),
        migrations.RemoveField(model_name="helper", name="surname"),
    ]
