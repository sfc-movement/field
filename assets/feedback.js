/* 모든 페이지 공통: 제안 및 개선사항 플로팅 버튼 · 모달 (Google Apps Script → 시트 저장 + 메일 알림) */
(() => {
  const FB_URL = 'https://script.google.com/macros/s/AKfycbyt4G1ki2iC1COk8BoJ8qYYFnfSNKZ4t12It-piI1IADSE_niqD5sIhABPNFgHsqZ0b/exec';
  const wrap = document.createElement('div');
  wrap.className = 'fb-fab-wrap';
  wrap.innerHTML = `<button type="button" class="fb-fab" aria-haspopup="dialog" aria-controls="fb-modal">
    <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M4 4.5h12a1.5 1.5 0 0 1 1.5 1.5v7.5A1.5 1.5 0 0 1 16 15H8.5L4.5 18v-3H4a1.5 1.5 0 0 1-1.5-1.5V6A1.5 1.5 0 0 1 4 4.5Z"/>
      <path d="M6.8 8.7h6.4M6.8 11.5h4.2"/>
    </svg><span>제안·개선</span></button>`;

  const bg = document.createElement('div');
  bg.className = 'fb-backdrop';
  bg.id = 'fb-modal';
  bg.setAttribute('role', 'dialog');
  bg.setAttribute('aria-modal', 'true');
  bg.setAttribute('aria-labelledby', 'fb-title');
  bg.setAttribute('aria-hidden', 'true');
  bg.innerHTML = `<div class="fb-dialog">
    <div class="fb-bar" aria-hidden="true"></div>
    <div class="fb-scroll">
      <div class="fb-head">
        <h2 id="fb-title">제안 및 개선사항</h2>
        <button type="button" class="fb-close" aria-label="창 닫기">
          <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15"/></svg>
        </button>
      </div>
      <p class="fb-desc">홈페이지 이용 중 떠오른 제안이나 고칠 점을 남겨 주세요. 확인 후 반영하겠습니다.</p>
      <form class="fb-form" novalidate>
        <fieldset class="fb-field fb-cats-wrap">
          <legend>구분 <span class="fb-req" aria-hidden="true">*</span></legend>
          <div class="fb-cats">
            <label><input type="radio" name="category" value="제안·개선" checked><span>제안·개선</span></label>
            <label><input type="radio" name="category" value="오류 제보"><span>오류 제보</span></label>
            <label><input type="radio" name="category" value="자료 요청"><span>자료 요청</span></label>
            <label><input type="radio" name="category" value="기타"><span>기타</span></label>
          </div>
        </fieldset>
        <div class="fb-field">
          <label for="fb-msg">내용 <span class="fb-req" aria-hidden="true">*</span></label>
          <textarea id="fb-msg" name="message" rows="5" required maxlength="3000" placeholder="불편한 점, 보완할 내용, 바라는 기능 등을 자유롭게 적어 주세요."></textarea>
        </div>
        <div class="fb-row">
          <div class="fb-field">
            <label for="fb-name">이름 <span class="fb-opt">(선택)</span></label>
            <input id="fb-name" name="name" type="text" maxlength="60" autocomplete="name" placeholder="예: 홍길동">
          </div>
          <div class="fb-field">
            <label for="fb-contact">연락처 <span class="fb-opt">(선택)</span></label>
            <input id="fb-contact" name="contact" type="text" maxlength="100" placeholder="이메일 또는 전화번호">
          </div>
        </div>
        <input class="fb-hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <p class="fb-info">현재 보고 계신 페이지 주소가 함께 전달되며, 남겨주신 연락처는 답변 안내 용도로만 사용합니다.</p>
        <p class="fb-err" role="alert" hidden></p>
        <button type="submit" class="fb-submit">의견 보내기</button>
      </form>
      <div class="fb-done" hidden>
        <div class="fb-done-ico" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 13l4.5 4.5L19 8"/></svg>
        </div>
        <h3>소중한 의견을 받았어요</h3>
        <p>남겨주신 내용은 담당 간사가 확인해 반영하겠습니다.</p>
        <div class="fb-done-btns">
          <button type="button" class="fb-submit fb-done-close">닫기</button>
          <button type="button" class="fb-again">추가로 남기기</button>
        </div>
      </div>
    </div>
  </div>`;
  document.body.append(wrap, bg);

  const btn = wrap.querySelector('.fb-fab');
  const closeBtn = bg.querySelector('.fb-close');
  const form = bg.querySelector('.fb-form');
  const msgEl = bg.querySelector('#fb-msg');
  const errEl = bg.querySelector('.fb-err');
  const submitBtn = form.querySelector('.fb-submit');
  const doneEl = bg.querySelector('.fb-done');
  const descEl = bg.querySelector('.fb-desc');
  let busy = false;

  const reset = () => {
    form.reset();
    errEl.hidden = true;
    errEl.textContent = '';
    form.hidden = false;
    descEl.hidden = false;
    doneEl.hidden = true;
    submitBtn.disabled = false;
    submitBtn.textContent = '의견 보내기';
  };
  const open = () => {
    reset();
    bg.classList.add('open');
    bg.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    requestAnimationFrame(() => msgEl.focus());
  };
  const close = () => {
    if (!bg.classList.contains('open')) return;
    bg.classList.remove('open');
    bg.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    btn.focus();
  };

  btn.addEventListener('click', open);
  closeBtn.addEventListener('click', close);
  bg.querySelector('.fb-done-close').addEventListener('click', close);
  bg.querySelector('.fb-again').addEventListener('click', () => { reset(); msgEl.focus(); });
  bg.addEventListener('click', e => { if (e.target === bg) close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && bg.classList.contains('open')) close(); });

  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (busy) return;
    const message = msgEl.value.trim();
    if (!message) {
      errEl.textContent = '내용을 입력해 주세요.';
      errEl.hidden = false;
      msgEl.focus();
      return;
    }
    busy = true;
    errEl.hidden = true;
    submitBtn.disabled = true;
    submitBtn.textContent = '보내는 중…';
    try {
      const payload = {
        site: '영역운동',
        category: form.category.value,
        message,
        name: form.name.value.trim(),
        contact: form.contact.value.trim(),
        website: form.website.value,
        pageTitle: document.title,
        pageUrl: location.href
      };
      const res = await fetch(FB_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify(payload)
      });
      const data = await res.json();
      if (!res.ok || !data.ok) throw new Error((data && data.error) || '전송 실패');
      form.hidden = true;
      descEl.hidden = true;
      doneEl.hidden = false;
      bg.querySelector('.fb-done-close').focus();
    } catch (err) {
      errEl.textContent = (err && err.message && err.message !== 'Failed to fetch') ? err.message : '전송하지 못했어요. 잠시 후 다시 시도해 주세요.';
      errEl.hidden = false;
      submitBtn.disabled = false;
      submitBtn.textContent = '의견 보내기';
    } finally {
      busy = false;
    }
  });
})();
