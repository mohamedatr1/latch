import type { ReactNode } from "react";

function Svg({ children, size = 20 }: { children: ReactNode; size?: number }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
    >
      {children}
    </svg>
  );
}

export function IconLogo({ size = 26 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" aria-hidden="true" focusable="false">
      <path
        d="M12 2.5 20.5 7.3v9.4L12 21.5 3.5 16.7V7.3L12 2.5Z"
        stroke="currentColor"
        strokeWidth="1.9"
        strokeLinejoin="round"
      />
      <path d="M12 8.2 15.8 10.4v3.5L12 16.1l-3.8-2.2v-3.5L12 8.2Z" fill="currentColor" opacity="0.85" />
    </svg>
  );
}

export const IconDashboard = (p: { size?: number }) => (
  <Svg {...p}>
    <rect x="3.5" y="3.5" width="7" height="7" rx="1.8" />
    <rect x="13.5" y="3.5" width="7" height="7" rx="1.8" />
    <rect x="3.5" y="13.5" width="7" height="7" rx="1.8" />
    <rect x="13.5" y="13.5" width="7" height="7" rx="1.8" />
  </Svg>
);

export const IconWorkflow = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M12 2.8 21 7.6v8.8l-9 4.8-9-4.8V7.6l9-4.8Z" />
    <path d="M3.2 7.6 12 12l8.8-4.4" />
    <path d="M12 12v9" />
  </Svg>
);

export const IconPlay = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="12" cy="12" r="8.6" />
    <path d="M10.2 8.8 15.6 12l-5.4 3.2V8.8Z" fill="currentColor" stroke="none" />
  </Svg>
);

export const IconMonitor = (p: { size?: number }) => (
  <Svg {...p}>
    <rect x="3" y="4" width="18" height="12" rx="2" />
    <path d="M8.5 20.5h7M12 16v4.5" />
  </Svg>
);

export const IconLayers = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M12 3l9 5-9 5-9-5 9-5Z" />
    <path d="M3.5 12.5 12 17l8.5-4.5" />
    <path d="M3.5 16.8 12 21l8.5-4.2" />
  </Svg>
);

export const IconAlert = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M10.7 4.2 2.9 17.6A2.2 2.2 0 0 0 4.8 20.8h14.4a2.2 2.2 0 0 0 1.9-3.2L13.3 4.2a1.8 1.8 0 0 0-2.6 0Z" />
    <path d="M12 10v4.4M12 17.4h.01" />
  </Svg>
);

export const IconKey = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="8" cy="15.5" r="4.5" />
    <path d="m11.2 12.3 8.3-8.3M16 7l3 3M13.5 9.5l2 2" />
  </Svg>
);

export const IconPulse = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M2.5 12h4l2.7 7 4-14 2.8 7h5.5" />
  </Svg>
);

export const IconSettings = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M4 7h9M17 7h3M4 17h3M11 17h9M4 12h2M10 12h10" />
    <circle cx="15" cy="7" r="2.2" />
    <circle cx="9" cy="17" r="2.2" />
    <circle cx="8" cy="12" r="2.2" />
  </Svg>
);

export const IconChevronRight = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="m9 5 7 7-7 7" />
  </Svg>
);

export const IconChevronLeft = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="m15 5-7 7 7 7" />
  </Svg>
);

export const IconSearch = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="11" cy="11" r="7" />
    <path d="m20.5 20.5-4.6-4.6" />
  </Svg>
);

export const IconArrowUp = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M12 19V5M5.5 11.5 12 5l6.5 6.5" />
  </Svg>
);

export const IconArrowDown = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M12 5v14M18.5 12.5 12 19l-6.5-6.5" />
  </Svg>
);

export const IconUsers = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="9" cy="8.2" r="3.4" />
    <path d="M3 20c.5-3.4 2.9-5.4 6-5.4s5.5 2 6 5.4" />
    <path d="M15.6 5.3a3.4 3.4 0 0 1 0 5.9M17.8 14.9c1.9.8 3.1 2.5 3.4 5" />
  </Svg>
);

export const IconRun = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M6 4.5v15l13-7.5-13-7.5Z" fill="currentColor" stroke="none" opacity="0.9" />
  </Svg>
);

export const IconMoon = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M20.5 13.2A8.6 8.6 0 1 1 10.8 3.5a7 7 0 0 0 9.7 9.7Z" />
  </Svg>
);

export const IconSun = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="12" cy="12" r="4" />
    <path d="M12 2.5v2M12 19.5v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2.5 12h2M19.5 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
  </Svg>
);

export const IconCheck = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="12" cy="12" r="8.6" />
    <path d="m8.3 12.4 2.5 2.5 5-5.2" />
  </Svg>
);

export const IconClock = (p: { size?: number }) => (
  <Svg {...p}>
    <circle cx="12" cy="12" r="8.6" />
    <path d="M12 7.5V12l3 2" />
  </Svg>
);

export const IconLogout = (p: { size?: number }) => (
  <Svg {...p}>
    <path d="M9 21H6.5A2.5 2.5 0 0 1 4 18.5v-13A2.5 2.5 0 0 1 6.5 3H9" />
    <path d="m15 16 4-4-4-4M19 12H9.5M9.5 12 12 9.5M9.5 12 12 14.5" opacity="0" />
    <path d="m16 16 4-4-4-4M20 12H10" />
  </Svg>
);
