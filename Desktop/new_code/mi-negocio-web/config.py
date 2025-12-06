"""
Configuración para el entorno de producción.
Este archivo se puede usar para gestionar diferentes configuraciones
para desarrollo, pruebas y producción.
"""

import os

class Config:
    """Configuración base."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'clave-secreta-para-desarrollo'
    SITE_NAME = "Mi Negocio"
    DEBUG = False
    
class DevelopmentConfig(Config):
    """Configuración para desarrollo."""
    DEBUG = True
    
class ProductionConfig(Config):
    """Configuración para producción."""
    SECRET_KEY = os.environ.get('SECRET_KEY')
    # Configuración adicional para producción (base de datos, etc.)

# Configuración por entorno
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}