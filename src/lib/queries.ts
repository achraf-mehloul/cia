import { queryOptions } from "@tanstack/react-query";
import { api } from "./api";
export const CATEGORY_LABELS = { executive_board: "Executive Board", team_leaders: "Team Leaders", members: "Members" } as const;
export type TeamCategory = keyof typeof CATEGORY_LABELS;
export const GALLERY_CATEGORIES = ["Events", "Workshops", "Activities", "Projects"] as const;
export type Content = Record<string, any>;
export const contentQuery = queryOptions({ queryKey: ["site_content"], queryFn: () => api<Content>("/api/content", { auth: false }) });
export const specialtiesQuery = queryOptions({ queryKey: ["specialties"], queryFn: () => api<any[]>("/api/specialties", { auth: false }) });
export const teamQuery = queryOptions({ queryKey: ["team"], queryFn: () => api<any[]>("/api/team", { auth: false }) });
export const galleryQuery = queryOptions({ queryKey: ["gallery"], queryFn: () => api<any[]>("/api/gallery", { auth: false }) });
export async function signedDoc(_p: string | null | undefined): Promise<string | null> { return null; }
export async function resolveMedia(v: string | null | undefined): Promise<string | null> { return v ?? null; }
