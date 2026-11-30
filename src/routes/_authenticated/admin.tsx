import { useAuth } from "@/hooks/use-auth";
import { FrontendAdmin } from "@/components/admin/FrontendAdmin";
export default function Admin() {
  const { user, isAdmin, loading } = useAuth();
  if (loading) return <div className="p-10 text-center">جاري التحقق...</div>;
  if (!user || !isAdmin) return <div className="p-10 text-center text-destructive">غير مصرح لك بالوصول</div>;
  return <FrontendAdmin />;
}
