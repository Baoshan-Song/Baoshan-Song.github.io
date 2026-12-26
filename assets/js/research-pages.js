(function () {
  'use strict';
  document.addEventListener('click', function (event) {
    var preview = event.target.closest('[data-video-id]');
    if (!preview || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    document.querySelectorAll('.video-player').forEach(function (player) {
      player.replaceWith(player.originalPreview);
    });
    var frame = document.createElement('iframe');
    frame.className = 'video-player';
    frame.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(preview.dataset.videoId) + '?autoplay=1';
    frame.title = preview.dataset.videoTitle;
    frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
    frame.allowFullscreen = true;
    frame.referrerPolicy = 'strict-origin-when-cross-origin';
    frame.originalPreview = preview;
    preview.replaceWith(frame);
    frame.focus();
  });
}());
