"""Content-Security-Policy for a site that loads everything from itself."""

POLICY = "; ".join(
    (
        "default-src 'self'",
        # Coverage bars set their width inline; Tabler draws icons from data URLs.
        "style-src 'self' 'unsafe-inline'",
        "img-src 'self' data:",
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'",
        "frame-ancestors 'none'",
    )
)


def content_security_policy(get_response):
    def middleware(request):
        response = get_response(request)
        response.setdefault("Content-Security-Policy", POLICY)
        return response

    return middleware
