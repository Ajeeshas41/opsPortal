from django.core.management.base import BaseCommand
from django.apps import apps
from solutions.models import Solution

class Command(BaseCommand):
    help = 'Syncs Django apps with solution configurations into the Solution Registry.'

    def handle(self, *args, **options):
        self.stdout.write("Starting Solution sync...")
        count = 0
        for app_config in apps.get_app_configs():
            if hasattr(app_config, 'solution_name'):
                obj, created = Solution.objects.update_or_create(
                    slug=getattr(app_config, 'solution_slug', app_config.label),
                    defaults={
                        'name': app_config.solution_name,
                        'app_label': app_config.label,
                        'is_page': getattr(app_config, 'solution_is_page', False),
                        'icon': getattr(app_config, 'solution_icon', ''),
                        'description': getattr(app_config, 'solution_description', ''),
                        'manage_url_name': getattr(app_config, 'solution_manage_url', ''),
                        'visitor_url_name': getattr(app_config, 'solution_visitor_url', ''),
                    }
                )
                action = "Created" if created else "Updated"
                self.stdout.write(self.style.SUCCESS(f"{action} {obj.name} (slug: {obj.slug})"))
                count += 1

        self.stdout.write(self.style.SUCCESS(f"Successfully synced {count} solutions."))
