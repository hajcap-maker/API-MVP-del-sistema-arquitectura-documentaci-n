class SolicitudCompraError(Exception):
    pass


class SolicitudCompraNoEncontradaError(SolicitudCompraError):
    pass


class InvalidStatusTransitionError(SolicitudCompraError):
    pass


class ForbiddenStatusChangeError(SolicitudCompraError):
    pass
