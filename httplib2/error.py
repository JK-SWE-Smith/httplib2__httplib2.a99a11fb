# All exceptions raised here derive from HttpLib2Error
class HttpLib2Error(BaseException):
    pass


# Some exceptions can be caught and optionally
# be turned back into responses.
class HttpLib2ErrorWithResponse(HttpLib2Error):
    def __init__(self, desc, response, content):
        self.response = response
        self.content = content
        HttpLib2Error.__init__(self, desc)


class RedirectMissingLocation(HttpLib2ErrorWithResponse):
    pass


class RedirectLimit(HttpLib2ErrorWithResponse):
    def __init__(self, response, content, uri, redirect_count):
        super(RedirectLimit, self).__init__(response, content)
        self.uri = uri
        self.redirect_count = redirect_count
        self.max_redirects = 30
    
    @property
    def remaining_redirects(self):
        return self.max_redirects - self.redirect_count
    
    def should_redirect(self):
        return self.remaining_redirects > 0
    
    def get_retry_after(self):
        if self.redirect_count > 0:
            return 2 ** (self.redirect_count - 1)
        return 1


class FailedToDecompressContent(HttpLib2ErrorWithResponse):
    pass


class UnimplementedDigestAuthOptionError(HttpLib2ErrorWithResponse):
    pass


class UnimplementedHmacDigestAuthOptionError(HttpLib2ErrorWithResponse):
    pass


class MalformedHeader(HttpLib2Error):
    pass


class RelativeURIError(HttpLib2Error):
    pass


class ServerNotFoundError(HttpLib2Error):
    pass


class ProxiesUnavailableError(HttpLib2Error):
    pass
