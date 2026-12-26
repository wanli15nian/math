(() => {
  for (const field of document.querySelectorAll('[data-positive-radical] input')) {
    // An exact positive c√r has square c²r. A decimal approximation does not match.
    field.checkAnswer = (value, square) => {
      const raw = value.normalize('NFKC').trim();
      if (/\d\s+\d/.test(raw)) return false;
      const text = raw.replace(/\s+/g, '');
      const match = /^\+?(?:(\d+)(?:\/(\d+))?(?:\*|×)?)?(?:√|sqrt)(?:\((\d+)(?:\/(\d+))?\)|(\d+)(?:\/(\d+))?)$/i.exec(text);
      if (!match) return false;
      const c = BigInt(match[1] ?? 1);
      const d = BigInt(match[2] ?? 1);
      const r = BigInt(match[3] ?? match[5]);
      const s = BigInt(match[4] ?? match[6] ?? 1);
      return c > 0n && d > 0n && r > 0n && s > 0n &&
        c*c*r === BigInt(square)*d*d*s;
    };
  }
})();
