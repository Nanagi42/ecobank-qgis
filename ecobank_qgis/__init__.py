def classFactory(iface):
    from .plugin import EcoBankPlugin

    return EcoBankPlugin(iface)
