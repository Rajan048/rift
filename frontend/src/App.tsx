import { useState, useEffect } from 'react';
import { api } from './services/api';
import InputSection from './components/InputSection';
import RunSummaryCard from './components/RunSummaryCard';
import ScoreBreakdownPanel from './components/ScoreBreakdownPanel';
import FixesAppliedTable from './components/FixesAppliedTable';
import CICDStatusTimeline from './components/Timeline';
import { Terminal, Code2 } from 'lucide-react';

function App() {
  const [loading, setLoading] = useState(false);
  const [taskId, setTaskId] = useState<string | null>(null);
  const [analysisData, setAnalysisData] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const handleAnalyze = async (formData: any) => {
    setLoading(true);
    setAnalysisData(null);
    setError(null);
    try {
      const { task_id } = await api.analyzeRepo(formData);
      setTaskId(task_id);
    } catch (err) {
      setError("Failed to start analysis. Ensure backend is running.");
      setLoading(false);
    }
  };

  // Polling logic
  useEffect(() => {
    let interval: any;
    if (taskId) {
      interval = setInterval(async () => {
        try {
          const statusData = await api.getTaskStatus(taskId);
          if (statusData.status === 'completed') {
            setAnalysisData(statusData.result);
            setLoading(false);
            setTaskId(null); // Stop polling
          } else if (statusData.status === 'failed') {
            setError(`Analysis Failed: ${statusData.error}`);
            setLoading(false);
            setTaskId(null);
          }
        } catch (err) {
          console.error("Polling error", err);
        }
      }, 2000); // Poll every 2 seconds
    }
    return () => clearInterval(interval);
  }, [taskId]);

  return (
    <div className="min-h-screen bg-rift-dark p-6 md:p-12">
      <div className="max-w-7xl mx-auto">
        <header className="mb-12 flex items-center justify-between">
          <div>
            <h1 className="text-4xl font-extrabold gradient-text mb-2">
              Autonomous DevOps Agent
            </h1>
            <p className="text-gray-400">RIFT 2026 HACKATHON • AI/ML Track</p>
          </div>
          <div className="hidden md:flex items-center gap-4 text-sm text-gray-500 font-mono">
            <span className="flex items-center gap-1"><Terminal className="w-4 h-4" /> v1.0.0</span>
            <span className="flex items-center gap-1"><Code2 className="w-4 h-4" /> Multi-Agent System</span>
          </div>
        </header>

        <InputSection onAnalyze={handleAnalyze} loading={loading} />

        {error && (
          <div className="bg-red-500/10 border border-red-500 text-red-500 p-4 rounded-lg mb-8 animate-pulse">
            {error}
          </div>
        )}

        {analysisData && (
          <div className="animate-fade-in-up">
            <RunSummaryCard data={analysisData} />

            <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
              <div className="md:col-span-2 space-y-8">
                <FixesAppliedTable fixes={analysisData.fixes} />
                <CICDStatusTimeline iterations={analysisData.history || []} />
              </div>
              <div className="space-y-8">
                <ScoreBreakdownPanel score={analysisData.score} />

                {/* Additional Info Card */}
                <div className="glass-card p-6">
                  <h3 className="text-lg font-bold text-gray-300 mb-4">Agent Capabilities</h3>
                  <ul className="space-y-2 text-sm text-gray-400">
                    <li className="flex items-center gap-2">✓ Smart Dependency Resolution</li>
                    <li className="flex items-center gap-2">✓ JSON-based Error Parsing</li>
                    <li className="flex items-center gap-2">✓ Full-File Contextual Fixes</li>
                    <li className="flex items-center gap-2">✓ Multi-Agent Orchestration</li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
