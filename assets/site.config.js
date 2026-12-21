// Settings the author fills in before publishing. Nothing personal belongs here: the feedback service keeps the
// inbox address on its side, and this file only names the service's form.
export const SITE = {
  // The public address of the tour page. Empty: share links use the page's own address (right once deployed).
  url: "https://adarshmishra0004.github.io/format-parity/",
  repo: "https://github.com/adarshmishra0004/format-parity",
  title: "It’s not the format. It’s the bits. MLX vs GGUF for AI agents on a Mac",
  // Where the films are served from (tools/make_media.mjs fills media/). A full URL also works.
  media: "media/",
  // Feedback straight to the author's inbox, through a form service (no server needed):
  //   { service: "formspree", id: "<form id from formspree.io, e.g. xyzabcd>" }
  //   { service: "web3forms", id: "<access key from web3forms.com>" }
  // Empty: the form offers a GitHub issue instead.
  feedback: { service: "", id: "" },
  // A Like also sends one short note through the feedback service, once per browser.
  sendLikes: true,
};
