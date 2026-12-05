"""Make a trial copy of the island page that wears Tomori's derived model (round C1).

    python prototypes/c1-tomori/tools/make_page.py

Reads dao-coi-nuoc.html (never writes it) and writes prototypes/c1-tomori/page.html: the same page with the few
replacements listed in PATCHES, and a <base href="/"> so that it still finds the dao-*.js assets from this folder.
The replacements are the whole of what code-notes.md asks the coordinator to put into the page; each must match
exactly once, so a change of the page under this script is reported instead of being patched over.
Replacements 1-7 dress her (round 2); 8-11 put her soles on the drawn ground (round 3, see TREAD_FUNCTIONS).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]

FIT_FUNCTIONS = r"""// Tomori's derived model (dao-tomori-*.js) wears her clothes: parts named C1_*, each with a far copy *_L1, drawn with one atlas whose quadrants are the four seasons.
// fitOutfit finds them once; fitShow keeps them in step with the hat rule, the island's level, the season, the quilt and the distance (called from vrmLod, each frame).
function fitOutfit(vrm){const F={part:{},mats:[],ears:[],sea:-1,hat:true};
  vrm.scene.traverse(o=>{if(!o.isMesh)return;if(/^C1_/.test(o.name))F.part[o.name]=o;for(const m of Array.isArray(o.material)?o.material:[o.material]){if(/^C1_/.test(m.name)&&!F.mats.includes(m))F.mats.push(m);if(/HAIR_06/.test(m.name)&&!F.ears.includes(o))F.ears.push(o)}});
  return F.part.C1_Base?F:null}
function fitShow(){const F=V.fit;if(!F)return;const far=!V.outOn,sea=seasonNow(),lv=V.lv||0,hat=!!F.hat;
  if(F.sea!==sea){F.sea=sea;for(const m of F.mats)for(const k of['map','shadeMultiplyTexture','emissiveMap'])if(m[k])m[k].offset.set(sea%2*.5,(sea>>1)*.5)}
  const on={C1_Base:true,C1_Skirt:!anim.tucked,C1_Hat:hat,C1_HatWorn:hat&&lv<=4,C1_HatRibbon:hat&&lv>=5,C1_HatFeather:hat&&lv>=9,C1_Winter:sea==3};
  for(const n in on){const a=F.part[n],b=F.part[n+'_L1'];if(a)a.visible=on[n]&&!(far&&b);if(b)b.visible=on[n]&&far}
  for(const o of F.ears)o.visible=!hat} // the hair's two ear tufts would stand through the crown
"""

TREAD_FUNCTIONS = r"""// Where Tomori's soles are (round C1-3). Under the old robe two things went unseen: the island bobs (island.position.y, +-.06) while she stood still in
// the scene, so the ground rose over her boots and fell away from them; and the paving lies above the ground the agent walks on (the ribbon .02-.05, its loose
// stones up to .08). treadAt is how far the drawn paving stands above hAt at a spot. treadPlant, once her legs are posed, moves her root so that the lowest of
// her four sole points (ankle and toe joints, less their rest heights V.sole) rests on what is drawn there: a standing foot is neither sunk nor floating, and a
// walking one meets the ground at each step. It holds while she stands or walks on open ground; seated, kneeling, indoors, on the bridge or the dock, and in the
// air she is where the agent puts her (plus the bob, which the seats and floors share).
const Tread={on:false,w:0,ray:new THREE.Raycaster(),o:new V3(),d:new V3(0,-1,0),h:[],p:new V3(),c:[]};
function treadAt(x,z,i){const A=anim.pathArt,t=anim.pathTier===undefined?Grow.tier('paths'):anim.pathTier;if(!A||t<2)return 0;
  const c=Tread.c[i]||(Tread.c[i]={x:1e9,z:0,y:0,t:-1,l:-1});if(Math.abs(c.x-x)+Math.abs(c.z-z)<.004&&c.t===t&&c.l===A.l)return c.y; // a foot that has not moved stands on what it stood on
  if(!Tread.w){const r=A.stones[0].parent.children.find(o=>o.name==='path ribbon'),P=r&&r.geometry.attributes.position;Tread.w=P?Math.hypot(P.getX(3)-P.getX(0),P.getZ(3)-P.getZ(0))/2:.3}
  let y=0;for(let si=0;si<PATHS.length&&(si<7||t>=3);si++){const[a,b]=PATHS[si],dx=b[0]-a[0],dz=b[1]-a[1],L=Math.hypot(dx,dz),u=((x-a[0])*dx+(z-a[1])*dz)/L,v=Math.abs((x-a[0])*dz-(z-a[1])*dx)/L;
    if(u>-.05&&u<L+.05&&v<Tread.w)y=Math.max(y,.02+si*.0011+.014*(1-Math.max(1/3,v/Tread.w)))} // the ribbon's own cross-section (loadPaths, row)
  if(y&&A.l<2){const g=hAt(x,z)+island.position.y,H=Tread.h;H.length=0;Tread.ray.set(Tread.o.set(x,g+.3,z),Tread.d);Tread.ray.far=.4;A.stones[0].raycast(Tread.ray,H);for(const q of H)y=Math.max(y,q.point.y-g)} // a loose stone under it, while the stones are drawn (the far shape stands as high as the near one)
  c.x=x;c.z=z;c.y=y;c.t=t;c.l=A.l;return y}
function treadPlant(){const S=V.sole,k=Tread.on&&S&&S.length?sstep(.4,.47,J.hip):0;if(!k)return;P_.root.updateMatrixWorld(true);
  const base=P_.root.position.y,p=Tread.p;let up=-1;for(let i=0;i<S.length;i++){S[i][0].getWorldPosition(p);up=Math.max(up,base+treadAt(p.x,p.z,i)-(p.y-S[i][1]))}
  P_.root.position.y=base+clamp(up,-.08,.1)*k}
"""

PATCHES = [
    ("loadBundled: load the derived model",
     "await loadScript('dao-model-1.js');await loadScript('dao-model-2.js');await loadScript('dao-model-3.js');",
     "await loadScript('dao-tomori-1.js');await loadScript('dao-tomori-2.js');"),
    ("fitOutfit and fitShow, before loadVRM",
     "async function loadVRM(buf,remember,bundled){",
     FIT_FUNCTIONS + "async function loadVRM(buf,remember,bundled){"),
    ("loadVRM: the derived model needs no robe",
     "V.custom=!bundled;V.robe=!!bundled;if(bundled)styleLinh(vrm);",
     "V.custom=!bundled;if(bundled)styleLinh(vrm);V.fit=bundled?fitOutfit(vrm):null;V.robe=!!bundled&&!V.fit;"),
    ("stepAgent: the hat rule drives the model's own hat",
     "P_.hat.visible=!AG.inside&&AG.cur!=='campSleep'&&AG.cur!=='campShelter'&&(!V.vrm||V.hat);",
     "P_.hat.visible=!AG.inside&&AG.cur!=='campSleep'&&AG.cur!=='campShelter'&&(!V.vrm||V.hat);if(V.fit){V.fit.hat=P_.hat.visible;P_.hat.visible=false}"),
    ("island level: remember it for the hat's ribbon and feather",
     "if(P_.hatFeather)P_.hatFeather.visible=lv>=9;",
     "if(P_.hatFeather)P_.hatFeather.visible=lv>=9;V.lv=lv;"),
    ("vrmLod: show the outfit's parts",
     "for(const m of L)m.visible=V.outOn}",
     "for(const m of L)m.visible=V.outOn;fitShow()}"),
    ("unloadVRM: forget the outfit",
     "function unloadVRM(forget){if(!V.vrm){if(forget)idbDel();return}V.outline=null;",
     "function unloadVRM(forget){if(!V.vrm){if(forget)idbDel();return}V.outline=null;V.fit=null;"),
    ("loadVRM: the rest heights of her sole points",
     "vrm.scene.updateMatrixWorld(true);const hipW=V.b.hips.getWorldPosition(new V3());const h0=Math.max(.1,hipW.y);V.s=.5/h0;",
     "vrm.scene.updateMatrixWorld(true);const hipW=V.b.hips.getWorldPosition(new V3());const h0=Math.max(.1,hipW.y);V.s=.5/h0;"
     "V.sole=['leftFoot','leftToes','rightFoot','rightToes'].map(n=>vrm.humanoid.getNormalizedBoneNode(n)).filter(Boolean).map(b=>[b,b.getWorldPosition(new V3()).y*V.s*HS]);"),
    ("stepAgent: her root follows the island's bob",
     "P_.root.position.set(AG.x,AG.y,AG.z);P_.root.rotation.y=AG.heading;",
     "P_.root.position.set(AG.x,AG.y+island.position.y*(1-sstep(.2,1.5,over)),AG.z);P_.root.rotation.y=AG.heading;"
     "Tread.on=!air&&!AG.inside&&groundAt(AG.x,AG.z)===hAt(AG.x,AG.z);"),
    ("treadAt and treadPlant, before applyVRM",
     "function applyVRM(dt){const m=V.vrm;",
     TREAD_FUNCTIONS + "function applyVRM(dt){const m=V.vrm;"),
    ("applyVRM: plant her soles once the legs are posed",
     "  if(Math.hypot(AG.x-V.lastX,AG.z-V.lastZ)>1.2){P_.root.updateMatrixWorld(true);m.update(0);m.springBoneManager?.reset()}",
     "  treadPlant();\n  if(Math.hypot(AG.x-V.lastX,AG.z-V.lastZ)>1.2){P_.root.updateMatrixWorld(true);m.update(0);m.springBoneManager?.reset()}"),
]


def write_page(patches, name, model_prefix=""):
    page = (ROOT / "dao-coi-nuoc.html").read_text(encoding="utf-8")
    for label, old, new in patches:
        found = page.count(old)
        if found != 1:
            raise SystemExit(f"PATCH FAILED ({label}): expected the text once, found it {found} times")
        page = page.replace(old, new)
    if model_prefix:
        page = page.replace("loadScript('dao-tomori-", f"loadScript('{model_prefix}dao-tomori-")
    first = '<meta charset="utf-8">'
    if page.count(first) != 1:
        raise SystemExit("no single charset line to put the <base> after")
    page = page.replace(first, first + '\n<base href="/">', 1)
    (HERE / name).write_text(page, encoding="utf-8", newline="\n")
    print(f"{name} written: {len(patches)} replacements, {len(page)} characters")


def main():
    write_page(PATCHES, "page.html")
    # round 2 as Astra judged it, kept for comparison pictures only: its model (a copy in build/r2/) and the seven dressing
    # replacements, without the four that put her soles on the ground. Not part of what is handed over.
    if (HERE / "build" / "r2" / "dao-tomori-1.js").exists():
        write_page(PATCHES[:7], "page-r2.html", "prototypes/c1-tomori/build/r2/")


if __name__ == "__main__":
    main()
