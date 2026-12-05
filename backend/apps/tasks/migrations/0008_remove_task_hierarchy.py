from django.db import migrations


def require_independent_tasks(apps, schema_editor):
    task = apps.get_model("tasks", "Task")
    connection = schema_editor.connection
    with connection.cursor() as cursor:
        cursor.execute("LOCK TABLE tasks_task IN ACCESS EXCLUSIVE MODE")
    if task.objects.using(connection.alias).filter(parent_id__isnull=False).exists():
        raise RuntimeError("Task parent links exist. Preserve them and obtain an Owner-approved data plan.")


class Migration(migrations.Migration):
    dependencies = [("tasks", "0007_task_estimated_hours")]
    operations = [
        migrations.RunPython(require_independent_tasks, migrations.RunPython.noop),
        migrations.RemoveConstraint(model_name="task", name="task_not_own_parent"),
        migrations.RemoveIndex(model_name="task", name="task_ws_parent_created_idx"),
        migrations.RemoveField(model_name="task", name="parent"),
    ]
