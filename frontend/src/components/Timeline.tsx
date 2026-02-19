import React from 'react';
import { Activity } from 'lucide-react';

interface Iteration {
    iteration: number;
    status: string;
}

interface TimelineProps {
    iterations: Iteration[];
}

const CICDStatusTimeline: React.FC<TimelineProps> = ({ iterations }) => {
    if (!iterations || iterations.length === 0) return null;

    return (
        <div className="glass-card p-6 mt-8">
            <h3 className="text-lg font-bold text-gray-300 mb-6 flex items-center gap-2">
                <Activity className="w-5 h-5 text-rift-secondary" /> CI/CD Iteration Timeline
            </h3>

            <div className="relative border-l-2 border-rift-border ml-3 space-y-8">
                {iterations.map((iter, idx) => (
                    <div key={idx} className="mb-8 ml-6 relative">
                        <span className="absolute -left-[35px] flex items-center justify-center w-8 h-8 rounded-full bg-rift-card border-2 border-rift-secondary text-rift-secondary font-bold text-xs">
                            {iter.iteration}
                        </span>
                        <div className="bg-rift-dark p-4 rounded-lg border border-rift-border shadow-md transition-all hover:border-rift-secondary/50">
                            <div className="flex justify-between items-center mb-2">
                                <span className="text-white font-bold text-sm">Iteration #{iter.iteration}</span>
                                <span className={`text-xs px-2 py-0.5 rounded ${iter.status === 'PASSED' ? 'bg-green-500/20 text-green-400' : 'bg-red-500/20 text-red-400'}`}>
                                    {iter.status}
                                </span>
                            </div>
                            <p className="text-gray-400 text-xs">Executed tests and validation checks.</p>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default CICDStatusTimeline;
