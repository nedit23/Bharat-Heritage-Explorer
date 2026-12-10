import React from 'react';
import { ShieldCheck, Users, Sparkles, Clock } from 'lucide-react';
import { useLanguage } from '../i18n/LanguageContext';

export default function SourceBadge({ type = 'verified', className = '' }) {
  const { t } = useLanguage();

  const configs = {
    verified: {
      icon: ShieldCheck,
      label: t.verifiedRecord,
      classes: 'bg-heritage-sage/15 text-heritage-sage border-heritage-sage/30',
    },
    community_verified: {
      icon: ShieldCheck,
      label: 'Community Verified',
      classes: 'bg-heritage-sage/15 text-heritage-sage border-heritage-sage/30',
    },
    community: {
      icon: Users,
      label: t.communityRecord,
      classes: 'bg-sandstone-200 text-heritage-brown border-sandstone-400',
    },
    under_review: {
      icon: Clock,
      label: 'Under Admin Review',
      classes: 'bg-amber-100 text-amber-900 border-amber-300',
    },
    pending: {
      icon: Clock,
      label: 'Pending Verification',
      classes: 'bg-sandstone-200 text-heritage-brown border-sandstone-400',
    },
    rejected: {
      icon: Users,
      label: 'Needs More Evidence',
      classes: 'bg-red-100 text-red-900 border-red-300',
    },
    ai: {
      icon: Sparkles,
      label: t.aiSummaryBadge,
      classes: 'bg-heritage-gold/15 text-heritage-brown border-heritage-gold/40',
    },
  };

  const cfg = configs[type] || configs.verified;
  const Icon = cfg.icon;

  return (
    <span
      className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-0.5 text-xs font-medium ${cfg.classes} ${className}`}
    >
      <Icon className="w-3.5 h-3.5" />
      {cfg.label}
    </span>
  );
}
