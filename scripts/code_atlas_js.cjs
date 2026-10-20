/* Static documentation extractor. Does not execute application code. */
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const acorn = require(path.join(root, 'artifacts/local/code-doc-tools/node_modules/acorn'));
const files = JSON.parse(fs.readFileSync(0, 'utf8'));
const output = { symbols: [], events: [], elements: [], parse_errors: [] };

for (const file of files) {
  const whole = fs.readFileSync(path.join(root, file), 'utf8');
  const blocks = file.endsWith('.html')
    ? [...whole.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script\s*>/gi)].map(m => ({
        code: m[1], offset: whole.slice(0, m.index + m[0].indexOf('>') + 1).split('\n').length - 1,
      }))
    : [{ code: whole, offset: 0 }];

  function elements(html, line, owner, dynamic) {
    // JS literals are decoded by Acorn; templates/concatenations retain placeholders.
    const re = /<(button|a|input|select|textarea|summary|div|span|img)\b([^>]*?)(?:>|$)/gi;
    for (const m of html.matchAll(re)) {
      const attrs = {};
      for (const a of m[2].matchAll(/([\w:-]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g)) attrs[a[1]] = a[2] ?? a[3] ?? a[4] ?? '';
      const handlers = Object.entries(attrs).filter(([k]) => /^on(click|change|submit|input|keydown|dblclick|contextmenu)$/.test(k));
      if (m[1].toLowerCase() !== 'button' && !handlers.length && !Object.keys(attrs).some(k => k.startsWith('data-') && k !== 'data-page-node-id')) continue;
      const after = html.slice(m.index + m[0].length);
      const end = after.indexOf('</' + m[1]);
      const body = (end >= 0 ? after.slice(0, end) : after.split('<')[0]).replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
      const item = { file, line: dynamic ? line : line + html.slice(0, m.index).split('\n').length - 1,
        tag: m[1].toLowerCase(), id: attrs.id || '', selector: attrs.id ? '#' + attrs.id : attrs.class ? '.' + attrs.class.split(' ')[0] : '',
        label: (attrs.title || attrs['aria-label'] || body || attrs.value || attrs.placeholder || '').slice(0, 150),
        handlers: Object.fromEntries(handlers), data: Object.keys(attrs).filter(k => k.startsWith('data-') && k !== 'data-page-node-id'),
        owner, dynamic, href: attrs.href || '' };
      output.elements.push(item);
    }
  }
  if (file.endsWith('.html')) {
    const staticHtml = whole.replace(/<script\b[^>]*>[\s\S]*?<\/script\s*>/gi, m => m.replace(/[^\n]/g, ' '));
    elements(staticHtml, 1, 'HTML', false);
  }

  for (const { code, offset } of blocks) {
    if (!code.trim()) continue;
    let ast;
    try { ast = acorn.parse(code, { ecmaVersion: 'latest', sourceType: file === 'x6_graph_view.js' ? 'module' : 'script', locations: true, allowReturnOutsideFunction: true }); }
    catch (error) { output.parse_errors.push({file, line: error.loc?.line + offset, message: error.message}); continue; }
    const source = n => code.slice(n.start, n.end);
    const staticString = n => {
      if (!n) return null;
      if (n.type === 'Literal' && typeof n.value === 'string') return n.value;
      if (n.type === 'TemplateLiteral') return n.quasis.map((q, i) => (q.value.cooked || q.value.raw) + (i < n.expressions.length ? '${…}' : '')).join('');
      if (n.type === 'BinaryExpression' && n.operator === '+') {
        const a = staticString(n.left), b = staticString(n.right);
        return a === null && b === null ? null : (a ?? '${…}') + (b ?? '${…}');
      }
      return null;
    };
    const functions = new Map();
    function walk(n, parent = null, owner = null) {
      if (!n || typeof n !== 'object' || !n.type) return;
      let current = owner;
      if (['FunctionDeclaration', 'FunctionExpression', 'ArrowFunctionExpression'].includes(n.type)) {
        let name = n.id?.name;
        if (!name && parent?.type === 'VariableDeclarator') name = source(parent.id);
        if (!name && parent?.type === 'AssignmentExpression') name = source(parent.left);
        if (!name && parent?.type === 'Property') name = source(parent.key);
        name ||= (owner ? owner.name + ' / ' : '') + 'callback@' + (offset + n.loc.start.line);
        current = { file, name, line: offset + n.loc.start.line, end: offset + n.loc.end.line,
          kind: 'function', calls: [], endpoints: [], storage: [], parent: owner?.name || '' };
        functions.set(n, current); output.symbols.push(current);
      }
      if (n.type === 'CallExpression') {
        const callee = source(n.callee);
        if (current && !current.calls.includes(callee)) current.calls.push(callee);
        const arg = staticString(n.arguments[0]);
        if (current && /(^|\.)(fetch|api|guardianApi|fetchJSON)$/.test(callee)) {
          const raw = source(n).slice(0, 500);
          current.endpoints.push({callee, target: arg ?? source(n.arguments[0] || n), expression: raw, line: offset + n.loc.start.line});
        }
        if (current && /(?:localStorage|sessionStorage|indexedDB)\./.test(callee)) current.storage.push(source(n).slice(0, 220));
        if (/(?:addEventListener|\.on)$/.test(callee) && arg &&
            (['click','change','submit','input','keydown','dblclick','contextmenu','pointerdown','pointerup','touchstart','touchend','wheel','dragover','drop'].includes(arg) || /^(?:node|edge|blank|cell|selection):/.test(arg))) {
          output.events.push({file, line: offset + n.loc.start.line, end: offset + n.loc.end.line,
            target: source(n.callee.object), event: arg, handler: n.arguments[1] ? source(n.arguments[1]).slice(0, 900) : '',
            owner: current?.name || 'top-level'});
        }
      }
      if (n.type === 'AssignmentExpression' && /\.on(click|change|submit|input|keydown|dblclick|contextmenu)$/.test(source(n.left))) {
        output.events.push({file, line: offset + n.loc.start.line, end: offset + n.loc.end.line,
          target: source(n.left), event: source(n.left).match(/\.on(\w+)$/)[1], handler: source(n.right).slice(0, 900), owner: current?.name || 'top-level'});
      }
      // X6 and file context menus use data objects instead of HTML buttons.
      if (n.type === 'ObjectExpression') {
        const props = new Map(n.properties.filter(p => p.type === 'Property')
          .map(p => [p.key.name || p.key.value, p.value]));
        if (props.has('label') && (props.has('action') || props.has('subItems'))) {
          output.elements.push({file, line: offset + n.loc.start.line, end: offset + n.loc.end.line,
            tag:'menu-item', id:'', selector:'', label:(staticString(props.get('label')) || source(props.get('label'))).slice(0,150),
            handlers:props.has('action') ? {action:source(props.get('action'))} : {submenu:source(props.get('subItems')).slice(0,900)},
            data:[], owner:current?.name || 'top-level', dynamic:true, href:''});
        }
      }
      const text = staticString(n);
      if (text && /<button\b|\bonclick=|\bdata-(?:pa-|edit|task|memory|evidence|output|close)/.test(text)) {
        // Extract the outermost concatenation, avoiding duplicate copies of each literal.
        if (!(parent && ((parent.type === 'BinaryExpression' && parent.operator === '+') || parent.type === 'TemplateLiteral'))) {
          elements(text, offset + n.loc.start.line, current?.name || 'top-level', true);
        }
      }
      for (const [key, value] of Object.entries(n)) {
        if (['loc','start','end','raw'].includes(key)) continue;
        if (Array.isArray(value)) value.forEach(child => walk(child, n, current));
        else if (value && typeof value === 'object') walk(value, n, current);
      }
    }
    walk(ast);
  }
}
process.stdout.write(JSON.stringify(output));
