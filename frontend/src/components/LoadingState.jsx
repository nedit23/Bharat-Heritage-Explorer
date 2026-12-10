import React from 'react';
import { Loader2 } from 'lucide-react';

export default function LoadingState({ message = 'Loading heritage records...' }) {
  return (
    <div className="flex flex-col items-center justify-center py-16 text-heritage-muted">
      <Loader2 className="w-8 h-8 animate-spin text-heritage-gold mb-3" />
      <p className="text-sm font-medium">{message}</p>
    </div>
  );
}
