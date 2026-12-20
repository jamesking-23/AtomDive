/* Realistic intro skies for ~/atomstudio. Two WebGL passes: a scene shader (sun, sky, hills, haze)
   renders into a texture with a "light" mask in alpha, then a post pass casts volumetric sun rays
   from that mask, adds bloom, tone-maps and adds film grain. Atom.realSky(canvas, variant) returns
   a state object (rise, scroll) like Atom.scene, or null when WebGL is unavailable. */
(function () {
  const Atom = window.Atom;

  const COMMON = `
precision highp float;
uniform vec2 uRes; uniform float uTime; uniform vec2 uSun; uniform vec2 uMouse; uniform float uWarm;
varying vec2 vUv;
float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float noise(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1.,0.)),u.x),mix(hash(i+vec2(0.,1.)),hash(i+vec2(1.,1.)),u.x),u.y);}
const mat2 M2=mat2(1.6,1.2,-1.2,1.6);
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<6;i++){v+=a*noise(p);p=M2*p;a*=.5;}return v;}
float fbm4(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*noise(p);p=M2*p;a*=.5;}return v;}
float ridged(vec2 p){float v=0.,a=.5;for(int i=0;i<6;i++){v+=a*(1.-abs(noise(p)*2.-1.));p=M2*p;a*=.5;}return v;}
float aspect(){return uRes.x/uRes.y;}
float sunEl(){return clamp((uSun.y-.2)/.7,0.,1.);}
// physically-flavoured sky: deep warm horizon, softer zenith, Mie glow around the sun
vec3 sky(vec2 uv){
  float el=sunEl();
  vec3 zen=mix(vec3(.62,.5,.46),vec3(.5,.62,.82),el);
  vec3 hor=mix(vec3(1.,.6,.2),vec3(1.,.86,.48),el);
  hor=mix(hor,vec3(1.,.34,.1),uWarm*.85); zen=mix(zen,vec3(.16,.08,.2),uWarm*.9);
  float h=clamp((uv.y-.3)/.7,0.,1.);
  vec3 c=mix(hor,zen,pow(h,.8));
  vec2 d=(uv-uSun)*vec2(aspect(),1.);float r=length(d);
  c+=vec3(1.,.55,.25)*exp(-r*2.2)*.55+vec3(1.,.78,.5)*exp(-r*7.)*.7+vec3(1.,.95,.85)*exp(-r*28.)*.9;
  return c;
}
float sunDisc(vec2 uv,float size){vec2 d=(uv-uSun)*vec2(aspect(),1.);return smoothstep(size,size*.86,length(d));}
vec3 sunCol(){return mix(vec3(1.,.55,.3),vec3(1.,.92,.78),sunEl());}
`;

  // 1. Golden hour: raymarched 3D savanna hills with aerial haze and soft shadows
  const GOLDEN = COMMON + `
float H(vec2 p){float h=fbm4(p*.045)*10.-4.;h+=fbm4(p*.18)*1.2;return h;}
vec3 camRay(vec2 uv,out vec3 ro,out vec3 sd){
  vec2 p=(uv-.5)*vec2(aspect(),1.);
  ro=vec3(uMouse.x*2.,3.2+uMouse.y*.4,uTime*.6);
  vec3 fw=normalize(vec3(uMouse.x*.08,.02,1.)),rt=normalize(cross(vec3(0.,1.,0.),fw)),up=cross(fw,rt);
  vec2 sp=(uSun-.5)*vec2(aspect(),1.);
  sd=normalize(fw+sp.x*rt*.9+sp.y*up*.9);
  return normalize(fw+p.x*rt*.9+p.y*up*.9);
}
void main(){
  vec2 uv=vUv;vec3 ro,sd;vec3 rd=camRay(uv,ro,sd);
  vec3 col=sky(uv);float mask=0.;
  float t=1.;bool hit=false;
  for(int i=0;i<110;i++){vec3 p=ro+rd*t;float d=p.y-H(p.xz);if(d<.003*t){hit=true;break;}t+=d*.45;if(t>220.)break;}
  if(hit){
    vec3 p=ro+rd*t;vec2 e=vec2(.08,0.);
    vec3 n=normalize(vec3(H(p.xz-e.xy)-H(p.xz+e.xy),2.*e.x,H(p.xz-e.yx)-H(p.xz+e.yx)));
    float sh=1.,st=.3;
    for(int i=0;i<14;i++){vec3 q=p+sd*st;float dd=q.y-H(q.xz);sh=min(sh,8.*dd/st);st+=max(.4,dd*.6);if(sh<0.)break;}
    sh=clamp(sh,0.,1.);
    float g=fbm4(p.xz*.6);
    vec3 grass=mix(vec3(.42,.3,.12),vec3(.26,.28,.1),smoothstep(.35,.7,g));
    grass*=.75+.5*noise(p.xz*6.);
    float dif=clamp(dot(n,sd),0.,1.);
    vec3 lit=grass*(sunCol()*dif*sh*2.4+vec3(.45,.4,.4)*(.5+.5*n.y)*.45);
    float fog=1.-exp(-t*.016);
    vec3 fogc=mix(vec3(.92,.62,.36),vec3(1.,.82,.55),pow(max(dot(rd,sd),0.),6.));
    fogc=mix(fogc,sky(uv),.35);
    col=mix(lit,fogc,fog);
  }else{
    float s=sunDisc(uv,.07);col+=sunCol()*s*1.5;mask=s+.25*exp(-length((uv-uSun)*vec2(aspect(),1.))*6.);
    // thin high cloud streaks
    float c=fbm(vec2(uv.x*2.2+uTime*.004,uv.y*14.));c=smoothstep(.55,.85,c)*smoothstep(.45,.9,uv.y);
    col=mix(col,col*.82+vec3(.2,.1,.05)*0.,c*.5);mask*=1.-c*.6;
  }
  gl_FragColor=vec4(col*.5,clamp(mask,0.,1.));
}`;

  // 2. Breakthrough: the sun bursting through a broken cloud deck over hazy ridges
  const RAYS = COMMON + `
float ridge(float x,float seed,float amp){return fbm(vec2(x*1.4+seed,seed))*amp+fbm(vec2(x*7.+seed,seed*2.))*amp*.18;}
void main(){
  vec2 uv=vUv;float a=aspect();vec3 col=sky(uv);
  // clouds: stretched fbm, lit from the sun side, silver edges
  vec2 cp=vec2(uv.x*a*1.6+uTime*.006,uv.y*3.4);
  float den=smoothstep(.5,.78,fbm(cp))*smoothstep(.5,.66,uv.y);
  vec2 toS=normalize((uSun-uv)*vec2(a,1.)+.0001)*.035;
  float den2=smoothstep(.5,.78,fbm(cp+toS*vec2(1.6*a,3.4)))*smoothstep(.5,.66,uv.y+toS.y);
  float light=clamp(.55+(den-den2)*3.,0.,1.5);
  float near=exp(-length((uv-uSun)*vec2(a,1.))*3.);
  vec3 cc=mix(vec3(.38,.27,.26),vec3(1.,.8,.6),light)*(.6+near*1.4);
  cc+=vec3(1.,.75,.45)*pow(1.-den,4.)*near*2.;
  float band=1.;
  float sd=sunDisc(uv,.06);
  col+=sunCol()*sd*1.6;
  col=mix(col,cc,den*band);
  float mask=(sd+.35*near)*(1.-den*.97);
  // ridges with aerial perspective
  float sx=uMouse.x*.02;
  for(int i=0;i<4;i++){
    float fi=float(i);
    float y=.4-fi*.075+ridge(uv.x+sx*(fi+1.),fi*3.7+1.,.16-fi*.02)-.08;
    float m=smoothstep(y+.002,y-.002,uv.y);
    vec3 far=mix(vec3(.62,.36,.24),sky(vec2(uv.x,.35)),.45);
    vec3 nearc=vec3(.06,.04,.03);
    vec3 rc=mix(far,nearc,pow((fi+1.)/4.,1.2));
    rc*=.85+.3*fbm(vec2(uv.x*40.,uv.y*40.+fi));
    float rim=smoothstep(.012,0.,y-uv.y)*near*(1.-fi*.2);
    rc+=vec3(1.,.6,.3)*rim*.8;
    col=mix(col,rc,m);mask*=1.-m;
    // mist between ridges
    float mist=smoothstep(.06,0.,abs(uv.y-(y-.03)))*fbm(vec2(uv.x*3.+uTime*.01*(fi+1.),fi))*.55;
    col=mix(col,mix(vec3(1.,.8,.6),col,.3),mist*m);
  }
  gl_FragColor=vec4(col*.5,clamp(mask,0.,1.));
}`;

  // 3. Misty ridges: the Pearl layering, rendered with forest texture, haze and light shafts in mist
  const RIDGES = COMMON + `
void main(){
  vec2 uv=vUv;float a=aspect();vec3 col=sky(uv);
  float sd=sunDisc(uv,.075);col+=sunCol()*sd*1.5;
  float near=exp(-length((uv-uSun)*vec2(a,1.))*4.);
  float mask=sd+.3*near;
  for(int i=0;i<6;i++){
    float fi=float(i),k=fi/5.;
    float px=uv.x*a*(1.2+fi*.35)+uMouse.x*.05*(fi+1.)+fi*13.1;
    float base=.5-k*.36;
    float y=base+(ridged(vec2(px*.9,fi))-.55)*(.16-k*.05)+fbm(vec2(px*14.,fi*3.))*.012*(1.+k*2.);
    float m=smoothstep(y+.0015,y-.0015,uv.y);
    vec3 farc=mix(sky(vec2(uv.x,.32)),vec3(1.,.7,.45),.25);
    vec3 nearc=vec3(.09,.06,.04);
    vec3 rc=mix(farc,nearc,pow(k,.8));
    float tex=fbm(vec2(px*30.,uv.y*60.));
    rc*=.82+.35*tex*k;
    float rim=smoothstep(.01,0.,y-uv.y)*near*1.4*(1.-k*.6);
    rc+=sunCol()*rim*.7;
    col=mix(col,rc,m);mask*=1.-m;
    float mz=fbm(vec2(uv.x*2.5-uTime*.012*(1.+fi*.3),uv.y*8.+fi*5.));
    float mist=smoothstep(.09,0.,abs(uv.y-(base-.06)))*smoothstep(.35,.8,mz)*(1.-k*.4);
    vec3 mc=mix(vec3(.96,.86,.74),vec3(1.,.82,.55),near);
    col=mix(col,mc,mist*.75);
    mask+=mist*near*.35*(1.-m*.5);
  }
  gl_FragColor=vec4(col*.5,clamp(mask,0.,1.));
}`;

  // 4. Acacia plain: a vast savanna at sunrise, heat shimmer, acacia silhouettes and grass
  const ACACIA = COMMON + `
float seg(vec2 p,vec2 a,vec2 b,float w){vec2 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return smoothstep(w,w*.5,length(pa-ba*h));}
float tree(vec2 p,float s){
  p/=s;if(p.y<-.02||p.y>1.1||abs(p.x)>.8)return 0.;
  float t=seg(p,vec2(0.,0.),vec2(.02,.34),.035);
  t=max(t,seg(p,vec2(.02,.3),vec2(-.34,.72),.018));
  t=max(t,seg(p,vec2(.02,.3),vec2(-.1,.78),.016));
  t=max(t,seg(p,vec2(.02,.32),vec2(.16,.8),.016));
  t=max(t,seg(p,vec2(.02,.3),vec2(.42,.7),.018));
  t=max(t,seg(p,vec2(-.2,.52),vec2(-.5,.74),.012));
  float top=.86+fbm(vec2(p.x*5.,s*9.))*.06-.06*p.x*p.x;
  float bot=.68+fbm(vec2(p.x*7.,s*7.+3.))*.07+.1*p.x*p.x;
  float ex=smoothstep(.62,.5,abs(p.x)+fbm(vec2(p.y*9.,s))*.08);
  float can=smoothstep(.006,-.006,p.y-top)*smoothstep(-.006,.006,p.y-bot)*ex;
  can*=smoothstep(.28,.42,fbm(p*22.+s*5.));
  return clamp(max(t,can),0.,1.);
}
void main(){
  vec2 uv=vUv;float a=aspect();
  float hz=.3;
  vec2 q=uv;q.x+=(noise(vec2(uv.y*90.,uTime*2.))-.5)*.004*smoothstep(.12,0.,abs(uv.y-hz));
  vec3 col=sky(q);
  float sd=sunDisc(vec2(q.x,hz+(q.y-hz)*1.08),.1);
  col+=mix(vec3(1.,.4,.15),sunCol(),sunEl())*sd*1.6;
  float near=exp(-length((uv-uSun)*vec2(a,1.))*3.);
  float mask=sd+.3*near;
  // far hills
  float y1=hz+.035+fbm(vec2(uv.x*a*1.8+uMouse.x*.03,2.))*.07;
  float m1=smoothstep(y1+.002,y1-.002,uv.y);
  vec3 h1=mix(sky(vec2(uv.x,.3)),vec3(.5,.28,.2),.45);
  col=mix(col,h1,m1);mask*=1.-m1;
  // plain
  float m2=step(uv.y,hz);
  vec3 pl=mix(vec3(.55,.3,.14),vec3(.12,.07,.04),smoothstep(hz,0.,uv.y));
  pl*=.85+.3*fbm(vec2(uv.x*a*60.,uv.y*400.));
  pl+=vec3(1.,.6,.3)*near*.5*smoothstep(hz-.1,hz,uv.y);
  col=mix(col,pl,m2);mask*=1.-m2;
  // acacias at different distances
  vec2 P=(uv-vec2(0.,hz))*vec2(a,1.);float mx=uMouse.x*.03;
  float t1=tree(P-vec2(a*.08+mx,-.012),.14);
  float t2=tree((P-vec2(a*.84+mx*1.6,-.02))*vec2(-1.,1.),.3);
  float t3=tree(P-vec2(a*.4+mx*.5,.004),.1);
  float t4=tree(P-vec2(a*.5+mx*.4,.008),.06);
  vec3 sil=vec3(.07,.04,.03);
  col=mix(col,mix(h1,sil,.55),t4);col=mix(col,mix(h1,sil,.7),t3);
  col=mix(col,sil,max(t1,t2));
  mask*=1.-max(max(t1,t2),max(t3,t4));
  // foreground grass blades
  float gx=uv.x*a*160.;float gh=.05+.06*fbm(vec2(gx*.05,1.))+.035*noise(vec2(gx,3.))+.01*sin(uTime*1.5+gx*.3);
  float g=step(uv.y,gh*(.6+.6*smoothstep(.3,1.,abs(uv.x-.5)*2.)));
  col=mix(col,vec3(.05,.03,.02),g);mask*=1.-g;
  gl_FragColor=vec4(col*.5,clamp(mask,0.,1.));
}`;

  const POST = `
precision highp float;
uniform sampler2D T;uniform vec2 uSun;uniform vec2 uRes;uniform float uTime;uniform vec4 uRay;
varying vec2 vUv;
float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
void main(){
  vec4 s=texture2D(T,vUv);vec3 col=s.rgb*2.*1.2;
  vec2 d=(vUv-uSun)*uRay.x/48.;vec2 tc=vUv;float il=1.,acc=0.;
  float j=hash(vUv*uRes+uTime)*.9;tc-=d*j;
  for(int i=0;i<48;i++){tc-=d;acc+=texture2D(T,tc).a*il*uRay.z;il*=uRay.y;}
  vec3 rc=vec3(1.,.78,.5);
  col+=rc*acc*uRay.w;
  // soft bloom from the light mask
  float b=0.;for(int i=0;i<8;i++){float an=float(i)*.785;b+=texture2D(T,vUv+vec2(cos(an),sin(an))*.012).a;}
  col+=vec3(1.,.7,.4)*b/8.*.35;
  col=(col*(2.51*col+.03))/(col*(2.43*col+.59)+.14);
  vec2 v=vUv-.5;col*=1.-dot(v,v)*.55;
  col+=(hash(vUv*uRes+fract(uTime))-.5)*.035;
  gl_FragColor=vec4(pow(clamp(col,0.,1.),vec3(.95)),1.);
}`;

  const VS = 'attribute vec2 p;varying vec2 vUv;void main(){vUv=p*.5+.5;gl_Position=vec4(p,0.,1.);}';
  const VARIANTS = {
    golden: { fs: GOLDEN, ray: [.85, .955, .05, .9], sunX: .7 },
    rays: { fs: RAYS, ray: [1.0, .965, .06, 1.3], sunX: .68 },
    ridges: { fs: RIDGES, ray: [.9, .96, .055, 1.1], sunX: .7 },
    acacia: { fs: ACACIA, ray: [.8, .955, .05, 1.0], sunX: .62 }
  };

  Atom.realSky = function (cv, name, opt = {}) {
    const V = VARIANTS[name] || VARIANTS.golden;
    const gl = cv.getContext('webgl', { antialias: false, alpha: false, premultipliedAlpha: false });
    if (!gl) return null;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    const prog = (fs) => { const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, fs)); gl.bindAttribLocation(p, 0, 'p'); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); return p; };
    let P1, P2;
    try { P1 = prog(V.fs); P2 = prog(POST); } catch (e) { console.warn('realSky', e); return null; }
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    const tex = gl.createTexture(), fb = gl.createFramebuffer();
    const U = (p, n) => gl.getUniformLocation(p, n);
    const u1 = { res: U(P1, 'uRes'), time: U(P1, 'uTime'), sun: U(P1, 'uSun'), mouse: U(P1, 'uMouse'), warm: U(P1, 'uWarm') };
    const u2 = { res: U(P2, 'uRes'), time: U(P2, 'uTime'), sun: U(P2, 'uSun'), ray: U(P2, 'uRay'), T: U(P2, 'T') };
    const S = { rise: 0, scroll: 0, mx: 0, my: 0, warm: opt.warm || 0, real: true };
    let scale = opt.scale || (innerWidth < 800 ? .5 : .6), W = 0, H = 0, sm = [0, 0], visible = true, slow = 0;
    const size = () => {
      const d = Math.min(devicePixelRatio, 2) * scale;
      W = Math.max(2, Math.round(cv.clientWidth * d)); H = Math.max(2, Math.round(cv.clientHeight * d));
      cv.width = W; cv.height = H;
      gl.bindTexture(gl.TEXTURE_2D, tex);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, W, H, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
    };
    size(); new ResizeObserver(size).observe(cv);
    new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(cv);
    addEventListener('pointermove', e => { S.mx = e.clientX / innerWidth - .5; S.my = e.clientY / innerHeight - .5; });
    const base = opt.sunBase ?? .3;
    let last = performance.now();
    const frame = (ms) => {
      requestAnimationFrame(frame);
      const dt = ms - last; last = ms;
      if (!visible) return;
      // drop the resolution once if the device is struggling
      if (dt > 45 && ++slow > 40 && scale > .35) { scale *= .75; slow = 0; size(); }
      const t = Atom.reduce ? 12 : ms / 1000;
      sm[0] += (S.mx - sm[0]) * .04; sm[1] += (S.my - sm[1]) * .04;
      const sun = [opt.sunX ?? V.sunX, base + (S.scroll + S.rise) * .42];
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.viewport(0, 0, W, H); gl.useProgram(P1);
      gl.uniform2f(u1.res, W, H); gl.uniform1f(u1.time, t); gl.uniform2f(u1.sun, sun[0], sun[1]); gl.uniform2f(u1.mouse, sm[0], -sm[1]); gl.uniform1f(u1.warm, S.warm);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
      gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.useProgram(P2);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex); gl.uniform1i(u2.T, 0);
      gl.uniform2f(u2.res, W, H); gl.uniform1f(u2.time, t); gl.uniform2f(u2.sun, sun[0], sun[1]); gl.uniform4f(u2.ray, ...V.ray);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
    requestAnimationFrame(frame);
    S.bind = (hero) => {
      const G = window.gsap; if (!G || !window.ScrollTrigger) return;
      G.to(S, { scroll: 1, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: true } });
      const nav = document.querySelector('nav.top');
      if (nav) window.ScrollTrigger.create({ trigger: hero, start: 'bottom top+=70', onEnter: () => nav.classList.add('dk'), onLeaveBack: () => nav.classList.remove('dk') });
      const ht = hero.querySelector('.ht');
      if (ht) G.to(ht, { yPercent: -18, opacity: 0, ease: 'none', scrollTrigger: { trigger: hero, start: '35% top', end: 'bottom bottom', scrub: true } });
    };
    return S;
  };
})();
