import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer } from 'recharts';

interface ScoreBreakdownPanelProps {
    score: number;
}

const ScoreBreakdownPanel: React.FC<ScoreBreakdownPanelProps> = ({ score }) => {
    const data = [
        { name: 'Score', value: score, color: '#6d28d9' }, // Primary
        { name: 'Remaining', value: 100 - score, color: '#13131f' }, // Card bg
    ];

    return (
        <div className="glass-card p-6 flex flex-col items-center justify-center">
            <h3 className="text-lg font-bold text-gray-300 mb-4">Efficiency Score</h3>

            <div className="h-40 w-full relative">
                <ResponsiveContainer width="100%" height="100%">
                    <PieChart>
                        <Pie
                            data={data}
                            cx="50%"
                            cy="50%"
                            innerRadius={40}
                            outerRadius={60}
                            startAngle={90}
                            endAngle={-270}
                            dataKey="value"
                            stroke="none"
                        >
                            {data.map((entry, index) => (
                                <Cell key={`cell-${index}`} fill={entry.color} />
                            ))}
                        </Pie>
                    </PieChart>
                </ResponsiveContainer>
                <div className="absolute inset-0 flex items-center justify-center flex-col">
                    <span className="text-3xl font-bold text-white">{score}</span>
                    <span className="text-xs text-gray-500">POINTS</span>
                </div>
            </div>

            <div className="mt-4 w-full space-y-2">
                <div className="flex justify-between text-sm">
                    <span className="text-gray-400">Base Score</span>
                    <span className="text-white">100</span>
                </div>
                <div className="flex justify-between text-sm">
                    <span className="text-gray-400">Speed Bonus</span>
                    <span className="text-rift-success">+0</span>
                </div>
                <div className="flex justify-between text-sm">
                    <span className="text-gray-400">Penalties</span>
                    <span className="text-rift-error">-{100 - score}</span>
                </div>
            </div>
        </div>
    );
};

export default ScoreBreakdownPanel;
