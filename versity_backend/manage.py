#!/usr/bin/env python
import os, sys
if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'versity_backend.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError:
        raise ImportError('Django is required to run this project. See requirements.txt')
    execute_from_command_line(sys.argv)
