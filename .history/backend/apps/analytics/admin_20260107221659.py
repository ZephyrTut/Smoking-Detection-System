"""
Admin configuration for analytics module.

Note: Analytics module primarily provides API for statistics
and doesn't have its own models. It aggregates data from
detection and camera modules.
"""
from django.contrib import admin

# Analytics module uses data from detection and camera modules
# No custom models to register
