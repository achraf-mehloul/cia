import { Navigate } from "react-router-dom";
import { useAuth } from "@/hooks/use-auth";
import { Loading } from "@/components/site/ui";
export function ProtectedRoute({ children, adminOnly = false }: { children: React.ReactNode; adminOnly?: boolean }) {
  const { user, isAdmin, loading } = useAuth();
  if (loading) return <Loading />;
  if (!user) return <Navigate to="/auth" replace />;
  if (isAdmin && !adminOnly) return <Navigate to="/admin" replace />;
  if (!isAdmin && adminOnly) return <Navigate to="/dashboard" replace />;
  return <>{children}</>;
}
