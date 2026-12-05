// Dr. Scratchy edge worker: one canonical host, everything else 301s to it, then static assets.
const CANON = 'drscratchy.com';
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname !== CANON) {
      url.protocol = 'https:';
      url.hostname = CANON;
      url.port = '';
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  }
};
