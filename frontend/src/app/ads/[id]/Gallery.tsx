"use client";
import Image from "next/image";
import { useState, useRef } from "react";

export default function Gallery({title, photos}: {title: string; photos: string[]}) {
  const [index, setIndex] = useState(0);
  const start = useRef<number | null>(null);
  function move(delta: number) {
    setIndex(i => (i + delta + photos.length) % photos.length);
  }
  return <section aria-label="گالری عکس" className="gallery" tabIndex={0}
    onKeyDown={e => { if(e.key === "ArrowLeft") move(1); if(e.key === "ArrowRight") move(-1); }}
    onTouchStart={e => { start.current = e.touches[0].clientX; }}
    onTouchEnd={e => { if(start.current === null) return;
      const dx = e.changedTouches[0].clientX - start.current;
      if(Math.abs(dx) > 45) move(dx > 0 ? 1 : -1);
      start.current = null;
    }}>
    <div className="frame"><div className="strip" style={{transform: `translateX(${index * 100}%)`}}>
      {photos.map((src,i) => <div key={i} className="slide" aria-hidden={i !== index}>
        <Image fill unoptimized src={src} alt={title + "، عکس " + (i+1).toLocaleString("fa-IR")} />
      </div>)}</div></div>
    {photos.length > 1 && <div className="controls"><button aria-label="عکس قبلی" onClick={()=>move(-1)}>→</button>
    <span aria-live="polite">{(index+1).toLocaleString("fa-IR")} از {photos.length.toLocaleString("fa-IR")}</span>
    <button aria-label="عکس بعدی" onClick={()=>move(1)}>←</button></div>}
  </section>;
}
