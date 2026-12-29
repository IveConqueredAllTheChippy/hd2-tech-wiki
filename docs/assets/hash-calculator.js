// SPDX-License-Identifier: GPL-3.0-or-later
// MurmurHash64A (seed 0), its upper half, and FNV-1 32-bit, all in the browser.
(function () {
  "use strict";
  var MASK = (1n << 64n) - 1n;
  var MUL = 0xc6a4a7935bd1e995n;

  function murmur64a(bytes) {
    var n = bytes.length;
    var h = (BigInt(n) * MUL) & MASK;
    var i = 0;
    for (; i + 8 <= n; i += 8) {
      var k = 0n;
      for (var j = 7; j >= 0; j--) k = (k << 8n) | BigInt(bytes[i + j]);
      k = (k * MUL) & MASK;
      k ^= k >> 47n;
      k = (k * MUL) & MASK;
      h = ((h ^ k) * MUL) & MASK;
    }
    if (i < n) {
      var tail = 0n;
      for (var t = n - 1; t >= i; t--) tail = (tail << 8n) | BigInt(bytes[t]);
      h = ((h ^ tail) * MUL) & MASK;
    }
    h ^= h >> 47n;
    h = (h * MUL) & MASK;
    h ^= h >> 47n;
    return h;
  }

  function fnv1(bytes) {
    var h = 0x811c9dc5;
    for (var i = 0; i < bytes.length; i++) h = (Math.imul(h, 0x01000193) ^ bytes[i]) >>> 0;
    return h >>> 0;
  }

  function hex(value, width) { return value.toString(16).padStart(width, "0"); }

  function swap(h) { return h.match(/../g).reverse().join(""); }

  function start() {
    var input = document.getElementById("hash-input");
    var body = document.getElementById("hash-output");
    if (!input || !body || input.dataset.ready) return;
    input.dataset.ready = "1";
    var encoder = new TextEncoder();
    function update() {
      body.textContent = "";
      input.value.split(/\r?\n/).filter(Boolean).slice(0, 200).forEach(function (name) {
        var full = hex(murmur64a(encoder.encode(name)), 16);
        var row = document.createElement("tr");
        [name, full, swap(full), full.slice(0, 8), hex(fnv1(encoder.encode(name.toLowerCase())), 8)]
          .forEach(function (text, i) {
            var cell = document.createElement("td");
            var inner = document.createElement(i ? "code" : "span");
            inner.textContent = text;
            cell.appendChild(inner);
            row.appendChild(cell);
          });
        body.appendChild(row);
      });
    }
    input.addEventListener("input", update);
    update();
  }

  if (typeof module !== "undefined") module.exports = { murmur64a: murmur64a, fnv1: fnv1 };
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
