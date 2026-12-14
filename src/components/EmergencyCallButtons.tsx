import { HandHelping, MessageCircle } from "lucide-react";

// Direct crisis contact buttons shown across the site (Home, Support,
// Contact, Partners & Resources). These hand off to our standalone
// "thechatshack.lovable.app" crisis-contact tool - not a 999/emergency
// service - so we always keep a plain-text reminder underneath to call 999
// for a genuine emergency, matching the wording used on that tool's own
// pages.
const GET_HELP_URL = "https://thechatshack.lovable.app/get-help";
const CONTACT_US_URL = "https://thechatshack.lovable.app/";

export default function EmergencyCallButtons({ className = "" }: { className?: string }) {
  return (
    <div className={`space-y-3 ${className}`}>
      <a
        href={GET_HELP_URL}
        target="_blank"
        rel="noopener noreferrer"
        className="flex items-center gap-3 bg-red-600 hover:bg-red-700 text-white rounded-xl p-5 transition-colors"
      >
        <HandHelping className="w-8 h-8 flex-shrink-0" />
        <div>
          <p className="font-black text-lg">Get Help Now</p>
          <p className="text-white/90 text-sm mt-1">Tell us where you are and we'll call you back.</p>
        </div>
      </a>
      <a
        href={CONTACT_US_URL}
        target="_blank"
        rel="noopener noreferrer"
        className="flex items-center gap-3 bg-[#1a7a4a] hover:bg-[#156039] text-white rounded-xl p-5 transition-colors"
      >
        <MessageCircle className="w-7 h-7 flex-shrink-0" />
        <div>
          <p className="font-black text-lg">Ways to Contact Us</p>
          <p className="text-white/90 text-sm mt-1">See every way to get in touch with The ChatShack.</p>
        </div>
      </a>
      <p className="text-xs text-[#6a6a6a] text-center">
        In immediate danger? Call <a href="tel:999" className="font-bold underline">999</a> instead.
      </p>
    </div>
  );
}
