import React from 'react';
import { AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate } from 'remotion';
import { HookScene, SignScene, COLORS, FONT_DISPLAY, FONT_SERIF_ITALIC, FONT_SANS } from './scenes';

// 15s @ 30fps = 450 frames
// Higgsfield b-roll runs 0.5× speed → 5s original stretches to ~10s + last 5s hold via cover.
export const MarsCancerReel: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: COLORS.cosmos }}>
      {/* B-roll background: Higgsfield-generated warrior in moonlit water */}
      <VideoBackground />

      {/* Subtle dark scrim so text stays readable on top of the video */}
      <AbsoluteFill
        style={{
          background:
            'linear-gradient(180deg, rgba(20,18,43,0.35) 0%, rgba(20,18,43,0.15) 35%, rgba(20,18,43,0.55) 70%, rgba(20,18,43,0.85) 100%)',
        }}
      />

      {/* 0-3s: hook */}
      <Sequence from={0} durationInFrames={90}>
        <HookScene
          headline={'mars just\nentered\ncancer.'}
          subline={'the warrior\nmeets the water.'}
          punch="cancer"
        />
      </Sequence>

      {/* 3-7s: the ask */}
      <Sequence from={90} durationInFrames={120}>
        <SignScene
          glyph={'♋︎'}
          sign="cancer season"
          message="what you fight for shifts from winning to protecting."
          color={COLORS.gold}
        />
      </Sequence>

      {/* 7-11s: warning */}
      <Sequence from={210} durationInFrames={120}>
        <SignScene
          glyph={'♂︎'}
          sign="mars in water"
          message="old family patterns trigger. repeat them, or finally break them."
          color={COLORS.pink}
        />
      </Sequence>

      {/* 11-15s: CTA to birthhour.com */}
      <Sequence from={330} durationInFrames={120}>
        <BirthhourCta />
      </Sequence>
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B-roll: Higgsfield 5s video, slowed to 0.5× so it fills 10s, then holds.
// After 10s Remotion just shows the last available frame; the dark scrim above
// hides any freeze artifact, and by then the CtaScene is on-screen.
// ─────────────────────────────────────────────────────────────────────────────
const VideoBackground: React.FC = () => (
  <AbsoluteFill>
    <OffthreadVideo
      src={staticFile('video/01-mars-cancer.mp4')}
      playbackRate={0.5}
      muted
      style={{ width: '100%', height: '100%', objectFit: 'cover' }}
    />
  </AbsoluteFill>
);

// ─────────────────────────────────────────────────────────────────────────────
// Birthhour CTA — replaces the old soul.orbits CTA
// ─────────────────────────────────────────────────────────────────────────────
const BirthhourCta: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 14], [0, 1], { extrapolateRight: 'clamp' });
  const pulse = 1 + 0.04 * Math.sin(frame * 0.25);

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'center',
        alignItems: 'center',
        padding: 80,
        textAlign: 'center',
        opacity,
      }}
    >
      <div
        style={{
          fontFamily: FONT_SANS,
          fontSize: 24,
          fontWeight: 900,
          letterSpacing: 6,
          color: COLORS.gold,
          textTransform: 'uppercase',
          marginBottom: 40,
        }}
      >
        Free natal chart
      </div>
      <div
        style={{
          fontFamily: FONT_DISPLAY,
          fontSize: 120,
          lineHeight: 0.95,
          color: COLORS.moon,
          letterSpacing: -2,
          marginBottom: 40,
          whiteSpace: 'pre-line',
        }}
      >
        {'see your\nnatal mars.'}
      </div>
      <div
        style={{
          fontFamily: FONT_SERIF_ITALIC,
          fontSize: 44,
          color: COLORS.gold,
          marginBottom: 50,
        }}
      >
        the hour you arrived — read back to you.
      </div>
      <div
        style={{
          fontFamily: FONT_DISPLAY,
          fontSize: 60,
          letterSpacing: 3,
          color: COLORS.moon,
          textTransform: 'lowercase',
          transform: `scale(${pulse})`,
          padding: '18px 48px',
          border: `2px solid ${COLORS.gold}`,
          borderRadius: 999,
        }}
      >
        birthhour.com
      </div>
    </AbsoluteFill>
  );
};
