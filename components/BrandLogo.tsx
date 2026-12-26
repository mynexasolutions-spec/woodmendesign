'use client';

import React from 'react';

interface BrandLogoProps {
  size?: 'sm' | 'md' | 'lg';
  variant?: 'light' | 'dark';
  showTagline?: boolean;
  className?: string;
}

export default function BrandLogo({
  size = 'md',
  variant = 'light',
  showTagline = true,
  className = '',
}: BrandLogoProps) {
  const isLight = variant === 'light';
  const primaryText = isLight ? 'text-[#FAF5EE]' : 'text-[#24160E]';
  const subText = isLight ? 'text-[#E5A855]' : 'text-[#8C5E37]';

  const dimensions = {
    sm: { box: 'w-9 h-9', title: 'text-base tracking-[0.18em]', sub: 'text-[8px] tracking-[0.26em]' },
    md: { box: 'w-10 h-10 sm:w-11 sm:h-11', title: 'text-lg sm:text-xl tracking-[0.2em]', sub: 'text-[9px] tracking-[0.28em]' },
    lg: { box: 'w-12 h-12 sm:w-14 sm:h-14', title: 'text-xl sm:text-2xl tracking-[0.2em]', sub: 'text-[10px] tracking-[0.3em]' },
  }[size];

  return (
    <div className={`inline-flex items-center gap-3 select-none ${className}`}>
      {/* Carved Wood-Ring & Leaf Crest Emblem */}
      <div
        className={`${dimensions.box} relative rounded-full flex items-center justify-center shrink-0 shadow-md ${
          isLight
            ? 'bg-gradient-to-br from-[#2C1A10] to-[#140B06] border border-[#E5A855]/60'
            : 'bg-gradient-to-br from-[#3D2516] to-[#1E120A] border border-[#A67B52]'
        }`}
      >
        <svg
          viewBox="0 0 48 48"
          fill="none"
          xmlns="http://www.w3.org/2000/svg"
          className="w-[72%] h-[72%]"
          aria-hidden="true"
        >
          {/* Outer subtle wood growth ring */}
          <circle
            cx="24"
            cy="24"
            r="19"
            stroke="#E5A855"
            strokeWidth="1.4"
            strokeOpacity="0.45"
            strokeDasharray="6 3"
          />
          {/* Inner bowl / arc silhouette */}
          <path
            d="M11 25C11 32.18 16.82 37.5 24 37.5C31.18 37.5 37 32.18 37 25H11Z"
            stroke="#E5A855"
            strokeWidth="2.1"
            strokeLinejoin="round"
            fill="#E5A855"
            fillOpacity="0.16"
          />
          {/* Artisan Leaf / Timber Sprout rising from bowl */}
          <path
            d="M24 25V12.5"
            stroke="#FAF5EE"
            strokeWidth="2"
            strokeLinecap="round"
          />
          <path
            d="M24 21C24 21 16.5 19.5 15.5 13C20.5 12.5 23.5 16 24 21Z"
            fill="#E5A855"
          />
          <path
            d="M24 18.5C24 18.5 31 16.5 32.5 10.5C27.5 10.2 24.5 13.5 24 18.5Z"
            fill="#FAF5EE"
            fillOpacity="0.92"
          />
        </svg>
      </div>

      {/* Crisp High-Contrast Wordmark */}
      <div className="flex flex-col leading-none">
        <span
          className={`font-serif-display font-bold uppercase ${dimensions.title} ${primaryText} group-hover:text-[#E5A855] transition-colors`}
        >
          ARANYA
        </span>
        {showTagline && (
          <span className={`font-semibold uppercase mt-1 ${dimensions.sub} ${subText}`}>
            WOODCRAFT STUDIO
          </span>
        )}
      </div>
    </div>
  );
}
