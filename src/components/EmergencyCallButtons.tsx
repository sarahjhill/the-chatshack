import { AlertTriangle, Phone } from "lucide-react";

// Direct emergency contact buttons shown across the site (Home, Support,
// Contact, Partners & Resources). We used to hand people off to a
// third-party crisis service's live-location page here; per Scott/Sarah,
// this now just prompts a direct phone call instead - 999 for a
// life-threatening emergency, 111 (NHS, free, 24/7) for urgent but
// non-life-threatening help. `tel:` links open the phone dialer on mobile;
// on a computer they'll depend on the browser/OS having a calling app set up.
export default function EmergencyCallButtons({ className = "" }: { className?: string }) {
  return (
    <div className={`space-y-3 ${className}`}>
      <a
        href="tel:999"
        className="flex items-center gap-3 bg-red-600 hover:bg-red-700 text-white rounded-xl p-5 transition-colors"
      >
        <AlertTriangle className="w-8 h-8 flex-shrink-0" />
        <div>
          <p className="font-black text-lg">Life in danger? Call 999</p>
          <p className="text-white/90 text-sm mt-1">Or go to your nearest A&amp;E department.</p>
        </div>
      </a>
      <a
        href="tel:111"
        className="flex items-center gap-3 bg-[#1a7a4a] hover:bg-[#156039] text-white rounded-xl p-5 transition-colors"
      >
        <Phone className="w-7 h-7 flex-shrink-0" />
        <div>
          <p className="font-black text-lg">Urgent but not life-threatening? Call 111</p>
          <p className="text-white/90 text-sm mt-1">NHS 111 is free, 24/7, and can advise or arrange support.</p>
        </div>
      </a>
    </div>
  );
}
