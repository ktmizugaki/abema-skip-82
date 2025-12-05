const SKIP_SEC = 82;
const BUTTON_ELEMENT = (function() {
  let container = document.createElement('div');
  container.innerHTML =
    '<div class="com-vod-VODScreen__button">'
    + '<div class="com-vod-VideoControlTooltip-wrapper">'
    +   '<button class="com-vod-VideoControlButton" type="button">'
    +     '<span class="com-vod-VideoControlButton__icon"></span>'
    +   '</button>'
    +   '<span class="com-vod-VideoControlTooltip">'
    +     '<span class="com-a-Tooltip com-a-Tooltip--arrow-position-center"></span>'
    +   '</span>'
    + '</div>'
    +'</div>';
  container.getElementsByClassName('com-vod-VideoControlButton__icon')[0].innerText = '+'+SKIP_SEC;
  container.getElementsByClassName('com-a-Tooltip')[0].innerText = ''+SKIP_SEC+'秒早送り';
  return container.firstChild;
})();

(function() {
  'use strict';

  let lastUrl;

  function doFastFoward() {
    let video = document.querySelector('.com-vod-VODScreen__player video');
    if (video) {
      let skip = SKIP_SEC;
      if (video.duration) {
        skip = Math.min(skip, video.duration-video.currentTime-5);
      }
      video.currentTime += skip;
    }
  }
  BUTTON_ELEMENT.firstChild.addEventListener('click', doFastFoward);

  function addFastFowardButton() {
    let path = location.pathname;
    if (lastUrl === path) {
      return;
    }
    if (!path.match(/^\/video\/episode\//)) {
      lastUrl = path;
      return;
    }

    let buttons = document.getElementsByClassName('com-vod-VODScreen__button');
    if (!buttons || !buttons[2]) {
      return;
    }

    lastUrl = path;
    if (buttons[3] != BUTTON_ELEMENT) {
      buttons[2].parentNode.insertBefore(BUTTON_ELEMENT, buttons[2].nextSibling);
    }
  }

  setInterval(addFastFowardButton, 2000);
  addFastFowardButton();
})();
